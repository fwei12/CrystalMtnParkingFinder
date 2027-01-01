import pytest

from parking_tracker.config import Settings


def valid_environment():
    return {
        "SMTP_EMAIL": "sender@example.com",
        "SMTP_PASSWORD": "test-password",
        "NOTIFICATION_EMAILS": "one@example.com,two@example.com",
        "DATE_WANTED": "2026-03-22T07:00:00.000Z",
        "SMTP_PORT": "587",
        "CHECK_INTERVAL": "5",
        "RETRY_COUNT": "3",
        "RETRY_DELAY": "5",
    }


def test_settings_parse_and_validate(monkeypatch):
    for key, value in valid_environment().items():
        monkeypatch.setenv(key, value)

    settings = Settings.from_environment()

    assert settings.smtp_email == "sender@example.com"
    assert settings.notification_emails == ("one@example.com", "two@example.com")
    assert settings.smtp_port == 587


def test_invalid_email_is_rejected(monkeypatch):
    values = valid_environment()
    values["SMTP_EMAIL"] = "not-an-email"
    for key, value in values.items():
        monkeypatch.setenv(key, value)

    with pytest.raises(ValueError, match="SMTP_EMAIL"):
        Settings.from_environment()


def test_invalid_date_is_rejected(monkeypatch):
    values = valid_environment()
    values["DATE_WANTED"] = "March 22"
    for key, value in values.items():
        monkeypatch.setenv(key, value)

    with pytest.raises(ValueError, match="DATE_WANTED"):
        Settings.from_environment()
