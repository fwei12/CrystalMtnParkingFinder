"""Selenium-based parking availability checks."""

import logging
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import WebDriverException, TimeoutException

from .config import settings


logger = logging.getLogger(__name__)


class ParkingMonitor:
    def __init__(self) -> None:
        options = Options()
        options.add_argument("--headless")
        self.driver = webdriver.Chrome(
            service=Service(settings.chromedriver_path), options=options
        )
        self.wait = WebDriverWait(self.driver, timeout=15)

    def __enter__(self) -> "ParkingMonitor":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def check_availability(self) -> bool:
        for attempt in range(1, settings.retry_count + 1):
            try:
                self.driver.get(settings.parking_url)
                self.driver.refresh()
                self.wait.until(EC.presence_of_element_located((By.ID, "calendar")))

                available_dates = self.driver.find_elements(
                    By.CSS_SELECTOR, "div.calendar_day.fc-available"
                )
                return any(
                    date.get_attribute("data-date") == settings.date_wanted
                    for date in available_dates
                )
            except (WebDriverException, TimeoutException) as exc:
                logger.warning(
                    "Parking check failed (attempt %d/%d): %s",
                    attempt,
                    settings.retry_count,
                    exc,
                )
                if attempt < settings.retry_count:
                    time.sleep(settings.retry_delay)
        return False

    def close(self) -> None:
        try:
            self.driver.quit()
        except WebDriverException:
            logger.warning("Error while closing the browser", exc_info=True)
