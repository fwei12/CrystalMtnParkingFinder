from unittest.mock import patch

from parking_tracker.notifier import send_notification


def test_notification_uses_configured_recipients():
    smtp = patch("parking_tracker.notifier.smtplib.SMTP").start()
    try:
        send_notification()
        smtp.assert_called_once()
        smtp.return_value.__enter__.return_value.send_message.assert_called_once()
        message = smtp.return_value.__enter__.return_value.send_message.call_args.args[0]
        assert message["To"] == "recipient1@example.com, recipient2@example.com"
    finally:
        smtp.stop()
