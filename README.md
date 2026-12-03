# Demo - Mini file service

A small web service where users log in and upload files.

- `app.py` : HTTP routes (login, upload, profile)
- `auth.py` : passwords and session tokens
- `db.py` : database access (SQLite)
- `config.py` : settings shared by all files
- `deploy.sh` : deployment script for the server

Run locally:

    pip install flask
    python app.py

This project is a demonstration. It is meant to be audited.
