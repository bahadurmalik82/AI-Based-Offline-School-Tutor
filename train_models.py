"""Retrain the tutor's ML models and print the honestly measured metrics.

    python train_models.py

Runs in under a second. Prints the Logistic Regression accuracy on a
held-out test set (or on the training set when data is still small),
plus the real-vs-synthetic answer split.
"""
import os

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
    print(f"  Answers in database : {metrics['n_answers']} "
          f"({metrics['n_real']} real, {metrics['n_synthetic']} synthetic seed)")
    print(f"  Next-answer accuracy: {metrics['accuracy']} "
          f"(measured on {metrics['measured_on']})")
    print("  Models: Logistic Regression (next-answer), "
          "Decision Tree (difficulty), K-Means (student groups)")
