"""Send a test email using the project configuration."""

from parking_tracker.notifier import send_notification


if __name__ == "__main__":
    send_notification()
