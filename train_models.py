"""Retrain the tutor's ML models and print the honestly measured metrics.

    python train_models.py

Runs in under a second. Prints the Logistic Regression accuracy on a
held-out test set (or on the training set when data is still small).
Real answers only: if the database holds no real answers yet, it says
so and exits cleanly instead of inventing a number.
"""
import sys

from app import create_app
from app.database import get_db
from app.ml import Engine

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db = get_db()
        engine = Engine()
        metrics = engine.train(db)
    print("Offline School Tutor — model report")
    print(f"  Real answers in database : {metrics['n_real']}")
    if metrics["n_answers"] == 0:
        print("  No real answers yet — nothing to measure. Answer some"
              " quizzes first, then run this again.")
        sys.exit(0)
    print(f"  Next-answer accuracy: {metrics['accuracy']} "
          f"(measured on {metrics['measured_on']})")
    print("  Models: Logistic Regression (next-answer), "
          "Decision Tree (difficulty), K-Means (student groups)")
