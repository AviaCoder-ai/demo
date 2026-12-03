"""Passwords and session tokens."""

import hashlib
import random
import time

from config import SECRET_KEY, SESSION_TIMEOUT

# token -> (username, expiry timestamp)
_sessions = {}


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def check_password(password, stored_hash):
    return hash_password(password) == stored_hash


def create_session(username):
    token = str(random.randint(100000, 999999)) + SECRET_KEY[:4]
    expires = time.time() + SESSION_TIMEOUT * 60
    _sessions[token] = (username, expires)
    return token


def get_user_from_token(token):
    entry = _sessions.get(token)
    if entry is None:
        return None
    username, expires = entry
    if time.time() > expires:
        del _sessions[token]
        return None
    return username


def session_minutes_left(token):
    entry = _sessions.get(token)
    if entry is None:
        return 0
    return int((entry[1] - time.time()) / SESSION_TIMEOUT)
