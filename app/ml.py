"""Adaptive ML engine — real scikit-learn models, trained only on this
app's own quiz answers (synthetic seed data first, real answers as they
arrive). No model files are shipped and nothing is pickled: models train
in memory at startup and retrain as new answers come in, so there is no
pickle-version problem on any machine.

Models
------
1. Logistic Regression — predicts P(student answers the next question
   correctly) from [difficulty, accuracy so far, streak, level, subject].
2. Decision Tree — picks the next difficulty (1/2/3) from the student's
   recent accuracy, streak and last result.
3. K-Means (k=3) — groups students into Beginner / Developing / Strong
   from [accuracy, average difficulty, questions answered].

Accuracy is measured honestly: an 80/20 train/test split on whatever
answers exist. If fewer than 40 answers exist, the reported number is
training accuracy and is flagged as such. The dashboard always shows
how many of the answers are real vs synthetic seed data.
"""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

SUBJECTS = {
    "Maths": 0, "English": 1, "Science": 2, "Urdu": 3, "Sindhi": 4,
    "Islamiat": 5, "Social Studies": 6, "Computer": 7, "Life Skills": 8,
}


def _features(row):
    return [
        row["difficulty"],
        row["accuracy_before"],
        row["streak_before"],
        row["level_before"],
        SUBJECTS.get(row["subject"], 0),
    ]


class Engine:
    def __init__(self):
        self.predictor = None
        self.difficulty_tree = None
        self.kmeans = None
        self.scaler = None
        self.metrics = {
            "accuracy": None,
            "n_answers": 0,
            "n_real": 0,
            "n_synthetic": 0,
            "measured_on": "no data yet",
        }

    def train(self, db):
        rows = db.execute(
            "SELECT difficulty, accuracy_before, streak_before, level_before,"
            " subject, correct, is_synthetic FROM answers ORDER BY id"
        ).fetchall()
        self.metrics["n_answers"] = len(rows)
        self.metrics["n_real"] = sum(1 for r in rows if not r["is_synthetic"])
        self.metrics["n_synthetic"] = sum(1 for r in rows if r["is_synthetic"])
        if len(rows) < 10:
            self.metrics["accuracy"] = None
            self.metrics["measured_on"] = "too little data (need 10+ answers)"
            return self.metrics

        X = np.array([_features(r) for r in rows], dtype=float)
        y = np.array([r["correct"] for r in rows], dtype=int)

        if len(rows) >= 40 and len(set(y)) > 1:
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            self.predictor = LogisticRegression(max_iter=1000)
            self.predictor.fit(X_tr, y_tr)
            self.metrics["accuracy"] = round(
                float(self.predictor.score(X_te, y_te)), 3
            )
            self.metrics["measured_on"] = (
                f"held-out test set ({len(y_te)} answers)"
            )
        else:
            self.predictor = LogisticRegression(max_iter=1000)
            self.predictor.fit(X, y)
            self.metrics["accuracy"] = round(float(self.predictor.score(X, y)), 3)
            self.metrics["measured_on"] = (
                f"training set only ({len(y)} answers — small sample)"
            )

        # Difficulty tree: learn next difficulty from what just happened.
        nxt = []
        for r in rows:
            d = r["difficulty"] + (1 if r["correct"] else -1)
            nxt.append(max(1, min(3, d)))
        self.difficulty_tree = DecisionTreeClassifier(
            max_depth=4, random_state=42
        )
        self.difficulty_tree.fit(X, np.array(nxt, dtype=int))

        # K-Means groups over per-student aggregates.
        users = db.execute(
            "SELECT user_id, COUNT(*) n, AVG(correct) acc, AVG(difficulty) diff"
            " FROM answers GROUP BY user_id"
        ).fetchall()
        if len(users) >= 3:
            U = np.array(
                [[u["acc"], u["diff"], min(u["n"], 20)] for u in users],
                dtype=float,
            )
            self.scaler = StandardScaler()
            U_scaled = self.scaler.fit_transform(U)
            self.kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
            self.kmeans.fit(U_scaled)
        return self.metrics

    def predict_next_correct(self, difficulty, accuracy, streak, level, subject):
        if self.predictor is None:
            return None
        x = np.array(
            [[difficulty, accuracy, streak, level, SUBJECTS.get(subject, 0)]],
            dtype=float,
        )
        return round(float(self.predictor.predict_proba(x)[0][1]), 2)

    def choose_difficulty(self, accuracy, streak, level, subject, last_correct):
        """Next difficulty 1-3. Falls back to the student's level."""
        if self.difficulty_tree is None:
            return max(1, min(3, level))
        x = np.array(
            [[level, accuracy, streak, level, SUBJECTS.get(subject, 0)]],
            dtype=float,
        )
        # The tree was trained on [difficulty, accuracy, streak, level,
        # subject] -> next difficulty; feed the current level as difficulty.
        return int(self.difficulty_tree.predict(x)[0])

    def group_students(self, db):
        """Return {user_id: 'Beginner'|'Developing'|'Strong'}."""
        if self.kmeans is None or self.scaler is None:
            return {}
        users = db.execute(
            "SELECT user_id, COUNT(*) n, AVG(correct) acc, AVG(difficulty) diff"
            " FROM answers GROUP BY user_id"
        ).fetchall()
        if not users:
            return {}
        U = np.array(
            [[u["acc"], u["diff"], min(u["n"], 20)] for u in users], dtype=float
        )
        labels = self.kmeans.predict(self.scaler.transform(U))
        # Rank clusters by their centre's accuracy (column 0, unscaled
        # approximately via the scaler's mean).
        centres = self.scaler.inverse_transform(self.kmeans.cluster_centers_)
        order = np.argsort(centres[:, 0])  # lowest accuracy first
        names = {}
        for rank, cluster in enumerate(order):
            names[int(cluster)] = ["Beginner", "Developing", "Strong"][rank]
        return {u["user_id"]: names[int(l)] for u, l in zip(users, labels)}


_engine = None


def get_engine(db):
    """Cached engine; retrains when new answers arrived since last train."""
    global _engine
    n = db.execute("SELECT COUNT(*) c FROM answers").fetchone()["c"]
    if _engine is None or _engine.metrics["n_answers"] != n:
        _engine = Engine()
        _engine.train(db)
    return _engine
