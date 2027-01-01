"""HTTP-based parking availability checks."""

import logging
import time
from datetime import datetime

import requests

from .config import settings

logger = logging.getLogger(__name__)


class ParkingMonitor:
    """Query the resort's calendar endpoint without launching a browser."""

    def __init__(self, session: requests.Session | None = None) -> None:
        self.session = session or requests.Session()

    def __enter__(self) -> "ParkingMonitor":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def check_availability(self) -> bool:
        target_date = datetime.fromisoformat(
            settings.date_wanted.replace("Z", "+00:00")
        ).date().isoformat()
        url = f"{settings.parking_url.rstrip('/')}/events/"
        params = {"rettype": "collective", "start": target_date, "end": target_date}

        for attempt in range(1, settings.retry_count + 1):
            try:
                response = self.session.get(url, params=params, timeout=30)
                response.raise_for_status()
                events = response.json()
                return self._is_target_available(events, target_date)
            except (requests.RequestException, ValueError, TypeError) as exc:
                logger.warning(
                    "Parking API check failed (attempt %d/%d): %s",
                    attempt, settings.retry_count, exc,
                )
                if attempt < settings.retry_count:
                    time.sleep(settings.retry_delay)
        return False

    @staticmethod
    def _is_target_available(events: list[dict], target_date: str) -> bool:
        event = next(
            (item for item in events if item.get("start", "").startswith(target_date)),
            None,
        )
        if not event:
            return False
        return (
            event.get("className") == "fc-available"
            or event.get("rv", {}).get("className") == "fc-available"
        )

    def close(self) -> None:
        self.session.close()
