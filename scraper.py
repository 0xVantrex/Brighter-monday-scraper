
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.binary_location = "/usr/bin/chromium"
options.add_argument("--no-sandbox")
options.add_argument("--headless")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
driver.get("https://www.brightermonday.co.ke/jobs")

time.sleep(5)

jobs = driver.find_elements(By.CSS_SELECTOR, "[data-cy='listing-cards-components']")

print(f"Found {len(jobs)} jobs")

for job in jobs:
    try:
        title = job.find_element(By.CSS_SELECTOR, "p.text-lg")
        company = job.find_element(By.CSS_SELECTOR, "p.text-blue-700")
        print(title.text.strip())
        print(company.text.strip())
        print("---")
    except:
        pass

driver.quit()