"""Offline School Tutor — a simple offline ML tutor for village students.

Runs fully offline: Flask + SQLite + scikit-learn, no internet needed.
"""
import os
import secrets

from flask import Flask, abort, request

from .database import init_db
from .routes import bp


def _persistent_secret_key(instance_path):
    """A random secret key generated once and kept in instance/ (which
    is git-ignored), instead of a known default anyone could read in
    the source. Sessions survive restarts; the key never leaves the
    machine. SECRET_KEY env var still wins when set (e.g. Render)."""
    path = os.path.join(instance_path, ".secret_key")
    try:
        with open(path, encoding="utf-8") as fh:
            key = fh.read().strip()
        if len(key) >= 32:
            return key
    except OSError:
        pass
    key = secrets.token_hex(32)
    try:
        os.makedirs(instance_path, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(key)
        os.chmod(path, 0o600)
    except OSError:
        pass  # read-only disk: fall back to a per-process key
    return key


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(
        app.instance_path, "tutor.db"
    )
    if test_config:
        app.config.update(test_config)
    if os.environ.get("SECRET_KEY"):
        app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    elif app.config.get("TESTING"):
        if not app.config.get("SECRET_KEY"):
            app.config["SECRET_KEY"] = "test-key"
    else:
        app.config["SECRET_KEY"] = _persistent_secret_key(app.instance_path)

    # Session cookie hardening. Secure only behind HTTPS (env flag),
    # because the normal offline install is plain http://localhost.
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=bool(os.environ.get("FORCE_HTTPS")),
        MAX_CONTENT_LENGTH=1_000_000,  # forms are tiny; cap abuse
    )

    os.makedirs(app.instance_path, exist_ok=True)
    app.register_blueprint(bp)
    with app.app_context():
        init_db()

    @app.before_request
    def _csrf_origin_check():
        """CSRF defence without token plumbing in every form: browsers
        send Origin (or Referer) on POST; if it names a different host
        than the one serving us, the form did not come from our pages.
        Requests with neither header (curl, tests) are allowed — the
        SameSite=Lax cookie already blocks cross-site POST cookies."""
        if request.method != "POST":
            return None
        origin = request.headers.get("Origin") or \
            request.headers.get("Referer")
        if origin:
            from urllib.parse import urlparse
            if urlparse(origin).netloc != request.host:
                abort(403)
        return None

    @app.after_request
    def _security_headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "DENY")
        resp.headers.setdefault("Referrer-Policy", "same-origin")
        # Everything is local by design: no CDNs, no web fonts. Inline
        # script/style are the app's own (theme toggle, read-aloud).
        resp.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
            "font-src 'self'; connect-src 'self'; frame-ancestors 'none'; "
            "base-uri 'self'; form-action 'self'",
        )
        return resp

    return app
