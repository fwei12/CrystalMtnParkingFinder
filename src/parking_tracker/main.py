"""Command-line entry point for the parking monitor."""

import datetime
import time

from .config import CHECK_INTERVAL, DATE_WANTED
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
                print(f"Parking for {DATE_WANTED} is not available yet.")
                print("+" * 50)
            time.sleep(CHECK_INTERVAL)
    except KeyboardInterrupt:
        print("Stopping parking monitor.")
    finally:
        monitor.close()


if __name__ == "__main__":
    main()
