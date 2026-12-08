"""Run the Offline School Tutor.

Locally (offline):

    python run.py

Then open http://127.0.0.1:5000 in any browser. No internet needed.

On a host like Render the app binds 0.0.0.0 and takes its port from
the PORT environment variable (default 5000). Binding 0.0.0.0 does not
change the offline laptop version at all — it is still the same app,
still fully offline, still at http://127.0.0.1:5000 on your own machine.
"""
import os

from app import create_app

if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
