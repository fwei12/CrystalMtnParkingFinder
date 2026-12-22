# Parking Tracker

Monitors Crystal Mountain parking availability and sends an email notification.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install selenium
PYTHONPATH=src python -m parking_tracker.main
```

Copy `.env.example` to `.env` and fill in the local email settings before running.

To send a test notification:

```bash
PYTHONPATH=src python scripts/email_test.py
```
