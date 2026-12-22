"""Application configuration loaded from the project-local .env file."""

import os
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / ".env"


def _load_env_file() -> None:
    if not ENV_FILE.exists():
        return

    for raw_line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file()


def required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required configuration: {name}")
    return value


URL = os.getenv("PARKING_URL", "https://parking.crystalmountainresort.com/")
EMAIL = required("SMTP_EMAIL")
PASSWORD = required("SMTP_PASSWORD")
TO_EMAILS = required("NOTIFICATION_EMAILS")
DATE_WANTED = required("DATE_WANTED")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "5"))
CHROMEDRIVER_PATH = os.getenv(
    "CHROMEDRIVER_PATH", str(PROJECT_ROOT / "chrome-driver" / "chromedriver")
)
