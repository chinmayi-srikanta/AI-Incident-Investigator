import os

POSTGRES_USER = os.getenv("POSTGRES_USER", "investigator")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "")
POSTGRES_DB = os.getenv("POSTGRES_DB", "investigation")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
PROMETHEUS_URL = os.getenv("PROMETHEUS_URL", "http://localhost:9091")
LOG_DIR = os.getenv("LOG_DIR", "./logs")
# Incident platform (Operation Risk Monitor). From inside Docker, the host is host.docker.internal.
ORM_URL = os.getenv("ORM_URL", "http://host.docker.internal:3000")
ORM_EMAIL = os.getenv("ORM_EMAIL", "")
ORM_PASSWORD = os.getenv("ORM_PASSWORD", "")
