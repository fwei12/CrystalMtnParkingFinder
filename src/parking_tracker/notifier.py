"""Email notifications for parking availability."""

import logging
import smtplib
from email.mime.text import MIMEText

from .config import settings


logger = logging.getLogger(__name__)


def send_notification() -> None:
    recipients = list(settings.notification_emails)
    message = MIMEText(f"Parking is now available! Check here: {settings.parking_url}")
    message["Subject"] = "Parking Available!"
    message["From"] = settings.smtp_email
    message["To"] = ", ".join(recipients)

    logger.info("Sending availability notification to %d recipient(s)", len(recipients))
    with smtplib.SMTP(settings.smtp_server, settings.smtp_port, timeout=30) as server:
        server.starttls()
        server.login(settings.smtp_email, settings.smtp_password)
        server.send_message(message)

    logger.info("Notification email sent")
