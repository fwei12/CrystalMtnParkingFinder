# Parking Tracker

Monitors Crystal Mountain parking availability and sends an email notification.
The monitor uses the resort's calendar JSON endpoint directly, so Chrome and
ChromeDriver are not required at runtime.

## Project layout

```text
src/parking_tracker/
├── config.py       # Typed environment configuration and validation
├── monitor.py      # Parking calendar API client
├── notifier.py     # SMTP email notifications
└── main.py         # Polling loop and notification state
scripts/email_test.py
```

## Configuration

Copy `.env.example` to `.env` and fill in the local email settings:

```bash
cp .env.example .env
```

Set `SMTP_EMAIL` and `SMTP_PASSWORD` to a Gmail address and Gmail App Password.
Use comma-separated addresses in `NOTIFICATION_EMAILS`. `DATE_WANTED` must be
an ISO-8601 timestamp, such as `2026-03-22T07:00:00.000Z`.

`CHECK_INTERVAL` controls the time between checks. `RETRY_COUNT` and
`RETRY_DELAY` control retry behavior after temporary API or email failures.

The `.env` file is ignored by Git and must never be committed.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
PYTHONPATH=src python -m parking_tracker.main
```

To send a test notification:

```bash
PYTHONPATH=src python scripts/email_test.py
```

Run the test suite with:

```bash
PYTHONPATH=src pytest
```

Press `Ctrl+C` to stop the monitor. It logs availability checks, retries, and
notifications to the terminal.

## Troubleshooting

- `Missing required configuration`: check that `.env` exists and has all required values.
- SMTP authentication errors: create a Gmail App Password; your normal Gmail password will not work when 2-Step Verification is enabled.
- No availability detected: verify `DATE_WANTED` and check the resort website manually.
- API errors: the resort may have changed its endpoint or temporarily blocked requests.
