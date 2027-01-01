
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

APP_NAME = "Paşam AI Developer"
APP_VERSION = "0.1.0"

PROJECTS_DIR = BASE_DIR / "projects"
BACKUPS_DIR = BASE_DIR / "backups"

AI_PROVIDER = "xai"
AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "grok-4.7")

PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
BACKUPS_DIR.mkdir(parents=True, exist_ok=True)
