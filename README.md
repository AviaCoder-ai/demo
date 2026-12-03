# Demo - Mini file service

> **Warning: do not use this code in production.**
> This project contains intentional security flaws and bugs. It was written on purpose as a test case for **AviaCoder** code audits.

A small web service where users log in and upload files.

- `app.py` : HTTP routes (login, upload, profile)
- `auth.py` : passwords and session tokens
- `db.py` : database access (SQLite)
- `config.py` : settings shared by all files
- `deploy.sh` : deployment script for the server

Run locally, for testing only:

    pip install flask
    python app.py

This project is a demonstration. The flaws are deliberate: never deploy it, never reuse its code.
