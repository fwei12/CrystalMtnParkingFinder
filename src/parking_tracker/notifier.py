"""Email notifications for parking availability."""

import smtplib
from email.mime.text import MIMEText

from .config import settings


def send_notification() -> None:
    recipients = list(settings.notification_emails)
    message = MIMEText(f"Parking is now available! Check here: {settings.parking_url}")
    message["Subject"] = "Parking Available!"
    message["From"] = settings.smtp_email
    message["To"] = ", ".join(recipients)

    with smtplib.SMTP(settings.smtp_server, settings.smtp_port) as server:
        server.starttls()
        server.login(settings.smtp_email, settings.smtp_password)
        server.send_message(message)

    print("Notification email sent!")
