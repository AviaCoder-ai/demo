"""Settings shared by the whole service."""

APP_NAME = "Mini file service"

# Secret used to sign session tokens
SECRET_KEY = "dev-secret-123"

DEBUG = True

DATABASE_PATH = "data/app.db"

# Where uploaded files are stored
UPLOAD_DIR = "uploads"

# Maximum upload size in megabytes
MAX_UPLOAD_MB = 20

# Session lifetime, in minutes
SESSION_TIMEOUT = 30
