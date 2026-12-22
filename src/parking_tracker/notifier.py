"""Email notifications for parking availability."""

import smtplib
from email.mime.text import MIMEText

from .config import EMAIL, PASSWORD, SMTP_PORT, SMTP_SERVER, TO_EMAILS, URL


def send_notification() -> None:
    recipients = [email.strip() for email in TO_EMAILS.split(",") if email.strip()]
    message = MIMEText(f"Parking is now available! Check here: {URL}")
    message["Subject"] = "Parking Available!"
    message["From"] = EMAIL
    message["To"] = ", ".join(recipients)

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(message)

    print("Notification email sent!")
