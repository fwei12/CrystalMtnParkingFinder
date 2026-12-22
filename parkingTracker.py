import datetime
import time
import smtplib
from email.mime.text import MIMEText

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import (
    URL,
    EMAIL,
    PASSWORD,
    TO_EMAILS,
    DATE_WANTED,
    SMTP_SERVER,
    SMTP_PORT,
    CHECK_INTERVAL,
)


# Set up Selenium WebDriver
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in headless mode
service = Service("chrome-driver/chromedriver")  # Update with your chromedriver path
driver = webdriver.Chrome(service=service, options=chrome_options)

def check_availability_with_selenium():
    try:
        driver.get(URL)
        driver.refresh()
        time.sleep(1)
        page_source = driver.page_source
        file = open("page1.html", "w")
        file.write(page_source)
        file.close()
        available_dates = driver.find_elements(By.CSS_SELECTOR, "div.calendar_day.fc-available")
        print(len(available_dates))
        for date in available_dates:
            data = date.get_attribute("data-date")
            print(f"Available Date: {data}")
            if data == DATE_WANTED:
                return True
        driver.delete_all_cookies()
        driver.execute_script("window.localStorage.clear();")
        driver.execute_script("window.sessionStorage.clear();")
        return False

    except Exception as e:
        print(f"Error checking website with Selenium: {e}")
        return False

def send_notification():
    try:
        msg = MIMEText(f"Parking on 3/22 is now available! Check here: {URL}")
        msg["Subject"] = "Parking Available!"
        msg["From"] = EMAIL
        msg["To"] = TO_EMAILS  # Join recipients with a comma

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL, PASSWORD)
            server.send_message(msg)

            print("Notification email sent!")
    except Exception as e:
        print(f"Error sending email: {e}")


def main():
    while True:
        if check_availability_with_selenium():
            print("Parking available!")
            send_notification()
        else:
            print(datetime.datetime.now())
            print(f"Parking for {DATE_WANTED} not available. Checking again in 6 seconds...")
            print("+" * 50)
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
