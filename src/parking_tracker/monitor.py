"""Selenium-based parking availability checks."""

import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

from .config import settings


class ParkingMonitor:
    def __init__(self) -> None:
        options = Options()
        options.add_argument("--headless")
        self.driver = webdriver.Chrome(
            service=Service(settings.chromedriver_path), options=options
        )

    def check_availability(self) -> bool:
        try:
            self.driver.get(settings.parking_url)
            self.driver.refresh()
            time.sleep(1)

            available_dates = self.driver.find_elements(
                By.CSS_SELECTOR, "div.calendar_day.fc-available"
            )
            for date in available_dates:
                if date.get_attribute("data-date") == settings.date_wanted:
                    return True
            return False
        except Exception as exc:
            print(f"Error checking website with Selenium: {exc}")
            return False

    def close(self) -> None:
        self.driver.quit()
