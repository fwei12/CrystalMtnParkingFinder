"""Command-line entry point for the parking monitor."""

import logging
import smtplib
import time

from .config import settings
from .monitor import ParkingMonitor
from .notifier import send_notification


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    with ParkingMonitor() as monitor:
        previous_available = False
        try:
            while True:
                available = monitor.check_availability()
                if available and not previous_available:
                    logger.info("Parking became available")
                    for attempt in range(1, settings.retry_count + 1):
                        try:
                            send_notification()
                            break
                        except (OSError, smtplib.SMTPException) as exc:
                            logger.warning(
                                "Notification failed (attempt %d/%d): %s",
                                attempt,
                                settings.retry_count,
                                exc,
                            )
                            if attempt == settings.retry_count:
                                logger.error("Giving up on this notification cycle")
                            else:
                                time.sleep(settings.retry_delay)
                elif available:
                    logger.info("Parking remains available; notification already sent")
                else:
                    logger.info("Parking for %s is not available yet", settings.date_wanted)
                previous_available = available
                time.sleep(settings.check_interval)
        except KeyboardInterrupt:
            logger.info("Stopping parking monitor")


if __name__ == "__main__":
    main()
