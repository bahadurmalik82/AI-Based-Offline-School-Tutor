"""Per-form CSRF tokens (Phase 33, security v2).

Defence in depth on top of the Origin/Referer check in
``app/__init__.py`` and the SameSite=Lax session cookie: every POST
form carries a hidden ``csrf_token`` field whose value is a random
token stored in the visitor's session. A cross-site form cannot read
our pages, so it cannot know the token, and the POST is refused.

The token is created lazily the first time a form is rendered
(``csrf_token()`` in templates), survives normal navigation, and is
rotated whenever the privilege level changes (login, registration,
password change) so a token fixed before login is useless after it.
"""
import hmac
import secrets

from flask import request, session

SESSION_KEY = "_csrf_token"
FORM_FIELD = "csrf_token"


def csrf_token():
    """The session's CSRF token, creating it on first use.

    Exposed to templates as the ``csrf_token()`` Jinja global; every
    POST form embeds it as a hidden field."""
    token = session.get(SESSION_KEY)
    if not token:
        token = secrets.token_urlsafe(32)
        session[SESSION_KEY] = token
    return token


def rotate_csrf_token():
    """Replace the session's token with a fresh one (login/register/
    password change — session-fixation hygiene)."""
    session[SESSION_KEY] = secrets.token_urlsafe(32)
    return session[SESSION_KEY]


def csrf_token_valid():
    """True only if the submitted form token matches the session's,
    compared in constant time. A missing session token (the visitor
    never loaded one of our forms) or a missing/wrong field fails."""
    expected = session.get(SESSION_KEY)
    submitted = request.form.get(FORM_FIELD, "")
    if not expected or not submitted:
        return False
    return hmac.compare_digest(expected, submitted)
