"""Offline School Tutor — a simple offline ML tutor for village students.

Runs fully offline: Flask + SQLite + scikit-learn, no internet needed.
"""
import os
import secrets

from flask import Flask, abort, render_template, request, session

from .csrf import csrf_token, csrf_token_valid
from .database import init_db
from .i18n import LANG_NAMES, SUBJECT_BLURBS, SUBJECT_ICONS, SUBJECTS, get_labels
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
    # Templates embed {{ csrf_token() }} as a hidden field in every
    # POST form (see app/csrf.py).
    app.jinja_env.globals["csrf_token"] = csrf_token
    app.register_blueprint(bp)
    with app.app_context():
        init_db()

    @app.before_request
    def _csrf_origin_check():
        """First CSRF layer: browsers send Origin (or Referer) on
        POST; if it names a different host than the one serving us,
        the form did not come from our pages. Requests with neither
        header pass this layer but still need a valid per-form token
        (the check below) — and the SameSite=Lax cookie already
        blocks cross-site POST cookies."""
        if request.method != "POST":
            return None
        origin = request.headers.get("Origin") or \
            request.headers.get("Referer")
        if origin:
            from urllib.parse import urlparse
            if urlparse(origin).netloc != request.host:
                abort(403)
        return None

    @app.before_request
    def _csrf_token_check():
        """Second CSRF layer (Phase 33): every POST — login and
        register included, no exemptions — must carry the session's
        csrf_token hidden field, compared in constant time. A
        missing or wrong token gets the friendly 403 page."""
        if request.method != "POST":
            return None
        if not csrf_token_valid():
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

    def _error_page(code, heading, message):
        # App-level handlers run outside the blueprint, so the UI
        # context processor does not fire — pass the same values.
        lang = session.get("lang", "en")
        return render_template(
            "error.html", code=code, heading=heading, message=message,
            t=get_labels(lang), lang=lang, lang_names=LANG_NAMES,
            subject_icons=SUBJECT_ICONS, subject_blurbs=SUBJECT_BLURBS,
            all_subjects=SUBJECTS,
            simple_mode=session.get("simple_mode", False),
            young_mode=False), code

    @app.errorhandler(403)
    def _forbidden(_error):
        return _error_page(
            403,
            "That form could not be sent",
            "For your safety the tutor only accepts forms from its "
            "own pages. Go back, reload the page, and try again.")

    @app.errorhandler(404)
    def _not_found(_error):
        return _error_page(
            404,
            "Page not found",
            "That page does not exist here. Check the address, "
            "or pick a lesson below.")

    @app.errorhandler(500)
    def _server_error(_error):
        return _error_page(
            500,
            "Something went wrong",
            "The tutor hit a problem. Your progress is saved "
            "on this computer — try again, and if it keeps "
            "happening, tell your teacher.")

    return app
