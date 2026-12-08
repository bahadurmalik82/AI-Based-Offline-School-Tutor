"""Run the Offline School Tutor locally (offline).

    python run.py

Then open http://127.0.0.1:5000 in any browser. No internet needed.
"""
import os

from app import create_app

if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=False)
