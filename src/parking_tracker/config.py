"""Application configuration loaded from the project-local .env file."""

import os
import re
from dataclasses import dataclass
from datetime import datetime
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


def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required configuration: {name}")
    return value


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class Settings:
    parking_url: str
    smtp_email: str
    smtp_password: str
    notification_emails: tuple[str, ...]
    date_wanted: str
    smtp_server: str
    smtp_port: int
    check_interval: int
    retry_count: int
    retry_delay: int
    chromedriver_path: str

    @classmethod
    def from_environment(cls) -> "Settings":
        email = _required("SMTP_EMAIL")
        recipients = tuple(
            address.strip()
            for address in _required("NOTIFICATION_EMAILS").split(",")
            if address.strip()
        )
        date_wanted = _required("DATE_WANTED")

        if not EMAIL_PATTERN.fullmatch(email):
            raise ValueError("SMTP_EMAIL must be a valid email address")
        if not recipients or any(not EMAIL_PATTERN.fullmatch(address) for address in recipients):
            raise ValueError("NOTIFICATION_EMAILS must contain valid email addresses")
        try:
            datetime.fromisoformat(date_wanted.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("DATE_WANTED must be an ISO-8601 date/time") from exc

        try:
            smtp_port = int(os.getenv("SMTP_PORT", "587"))
            check_interval = int(os.getenv("CHECK_INTERVAL", "5"))
            retry_count = int(os.getenv("RETRY_COUNT", "3"))
            retry_delay = int(os.getenv("RETRY_DELAY", "5"))
        except ValueError as exc:
            raise ValueError(
                "SMTP_PORT, CHECK_INTERVAL, RETRY_COUNT, and RETRY_DELAY must be integers"
            ) from exc
        if not 1 <= smtp_port <= 65535:
            raise ValueError("SMTP_PORT must be between 1 and 65535")
        if check_interval <= 0:
            raise ValueError("CHECK_INTERVAL must be greater than zero")
        if retry_count <= 0 or retry_delay < 0:
            raise ValueError("RETRY_COUNT must be greater than zero and RETRY_DELAY cannot be negative")

        return cls(
            parking_url=os.getenv("PARKING_URL", "https://parking.crystalmountainresort.com/"),
            smtp_email=email,
            smtp_password=_required("SMTP_PASSWORD"),
            notification_emails=recipients,
            date_wanted=date_wanted,
            smtp_server=os.getenv("SMTP_SERVER", "smtp.gmail.com"),
            smtp_port=smtp_port,
            check_interval=check_interval,
            retry_count=retry_count,
            retry_delay=retry_delay,
            chromedriver_path=os.getenv(
                "CHROMEDRIVER_PATH", str(PROJECT_ROOT / "chrome-driver" / "chromedriver")
            ),
        )


settings = Settings.from_environment()
