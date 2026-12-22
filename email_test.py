import smtplib
from email.mime.text import MIMEText
from config import EMAIL, PASSWORD, TO_EMAILS, SMTP_SERVER, SMTP_PORT

def send_email(subject, message):
    recipients = [email.strip() for email in TO_EMAILS.split(",") if email.strip()]
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = ", ".join(recipients)  # Join recipients with a comma

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        print("Email sent to multiple recipients!")

send_email("Test Subject", "This is a test email message.")
