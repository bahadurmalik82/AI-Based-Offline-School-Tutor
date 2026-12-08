"""Routes — Phase 1: home page only. Lessons, quiz, auth and the
teacher dashboard are added in later phases.
"""
from flask import Blueprint, render_template

bp = Blueprint("main", __name__)


@bp.route("/")
def home():
    return render_template("home.html")
