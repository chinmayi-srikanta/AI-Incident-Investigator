import os

POSTGRES_USER = os.getenv("POSTGRES_USER", "investigator")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")
POSTGRES_DB = os.getenv("POSTGRES_DB", "investigation")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://localhost:9091")
LOG_DIR = os.getenv("LOG_DIR", "./logs")
