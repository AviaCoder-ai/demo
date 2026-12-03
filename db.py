"""Database access (SQLite)."""

import sqlite3

from config import DATABASE_PATH


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def init_db():
    conn = get_connection()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "username TEXT PRIMARY KEY, password_hash TEXT, role TEXT)"
    )
    conn.commit()
    conn.close()


def get_user(username):
    conn = get_connection()
    query = "SELECT username, password_hash, role FROM users WHERE username = '" + username + "'"
    row = conn.execute(query).fetchone()
    conn.close()
    return row


def add_user(username, password_hash, role="user"):
    conn = get_connection()
    conn.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
    conn.commit()
    conn.close()
