"""Command-line entry point for the parking monitor."""

import datetime
import time

from .config import settings
from .monitor import ParkingMonitor
from .notifier import send_notification


def main() -> None:
    monitor = ParkingMonitor()
    try:
        while True:
            if monitor.check_availability():
                print("Parking available!")
                send_notification()
            else:
                print(datetime.datetime.now())
                print(f"Parking for {settings.date_wanted} is not available yet.")
                print("+" * 50)
            time.sleep(settings.check_interval)
    except KeyboardInterrupt:
        print("Stopping parking monitor.")
    finally:
        monitor.close()


if __name__ == "__main__":
    main()
