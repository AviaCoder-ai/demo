"""HTTP routes of the mini file service."""

import os

from flask import Flask, jsonify, request

import auth
import db
from config import DEBUG, MAX_UPLOAD_MB, SESSION_TIMEOUT, UPLOAD_DIR

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_MB * 1024 * 1024


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    user = db.get_user(username)
    if user and auth.check_password(password, user[1]):
        token = auth.create_session(username)
        return jsonify({"token": token, "expires_in_minutes": SESSION_TIMEOUT})
    return jsonify({"error": "invalid credentials"}), 401


@app.route("/upload", methods=["POST"])
def upload():
    user = auth.get_user_from_token(request.headers.get("Authorization", ""))
    if user is None:
        return jsonify({"error": "not logged in"}), 401
    file = request.files["file"]
    path = os.path.join(UPLOAD_DIR, file.filename)
    file.save(path)
    return jsonify({"saved": path})


@app.route("/profile")
def profile():
    token = request.headers.get("Authorization", "")
    user = auth.get_user_from_token(token)
    if user is None:
        return jsonify({"error": "not logged in"}), 401
    return jsonify({"user": user, "minutes_left": auth.session_minutes_left(token)})


if __name__ == "__main__":
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    db.init_db()
    app.run(host="0.0.0.0", port=5000, debug=DEBUG)
