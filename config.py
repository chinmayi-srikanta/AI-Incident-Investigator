import os

POSTGRES_USER = os.getenv("POSTGRES_USER", "investigator")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")
POSTGRES_DB = os.getenv("POSTGRES_DB", "investigation")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")