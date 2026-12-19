import os
from pathlib import Path
import sys

from dotenv import load_dotenv

load_dotenv()

# Application directory path shunt
# This ensures that wherever this program is ran, app/
# is in the sys path.
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path: sys.path.insert(0, str(APP_DIR))

# Debug settings
DEBUG = os.getenv("DEBUG", 'false').lower() == "true"
TESTING = os.getenv("TESTING", 'false').lower() == "true"

# Session key
# This is required to sign a browser cookie, and is required in FastHTML applications.
SESSKEY = os.getenv("SESSKEY")
assert SESSKEY, "A session key is required to sign cookies. Set one in your .env."

# Application settings
APP_NAME = os.getenv("APP_NAME", "uv-fasthtml")
APP_DESCRIPTION = os.getenv("APP_DESCRIPTION", "A FastHTML template")
FOOTER_TEXT = os.getenv("FOOTER_TEXT", "© uv-fasthtml, 2026 - all rights reserved")
PORT = os.getenv("PORT", 5001)

# Telegram alert settings
TG_TOKEN = os.getenv("TG_TOKEN")
TG_ALERT_CHAT = os.getenv("TG_ALERT_CHAT")

# GitHub OAuth
GH_OAUTH_ID = os.getenv("GH_OAUTH_ID")
GH_OAUTH_SECRET = os.getenv("GH_OAUTH_SECRET")

# Database
DB_CONNECTION = os.getenv("DB_CONNECTION", "sqlite://database/database.sqlite3")
TORTOISE_ORM = {
    "connections": {
        "default": DB_CONNECTION
    },
    "apps": {
        "models" : {
            "models": ["models.models"],
            "default_connection": "default",
            "migrations": "app.migrations"
        }
    }
}
