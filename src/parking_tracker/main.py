"""Command-line entry point for the parking monitor."""

import datetime
import time

from .config import settings
from .monitor import ParkingMonitor
from .notifier import send_notification


def main() -> None:
    monitor = ParkingMonitor()
    previous_available = False
    try:
        while True:
            available = monitor.check_availability()
            if available and not previous_available:
                print("Parking became available!")
                send_notification()
            elif available:
                print("Parking remains available; notification already sent.")
            else:
                print(datetime.datetime.now())
                print(f"Parking for {settings.date_wanted} is not available yet.")
                print("+" * 50)
            previous_available = available
            time.sleep(settings.check_interval)
    except KeyboardInterrupt:
        print("Stopping parking monitor.")
    finally:
        monitor.close()


if __name__ == "__main__":
    main()
