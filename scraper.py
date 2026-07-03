# import requests
# from bs4 import BeautifulSoup
# import csv
# import time
# from datetime import datetime

# """Scrape job listings from BrighterMonday Kenya"""
# #Headers to avoid being blocked
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
# }
# #Base url for kenya jobs
# base_url = 'https://www.brightermonday.co.ke/jobs'
# jobs = []

# print("fetching job listings")
# response = requests.get(base_url, headers=headers, timeout=10)
# response.raise_for_status()
# soup = BeautifulSoup(response.content, 'html.parser')

# print(response.status_code)
# print(soup.prettify()[:2000])

#     # Find job cards - looking for common patterns
#     # BrighterMonday uses specific classes for job listings
# job_cards = soup.find_all("div", {"data-cy": "listing-cards-components"})

# for job in jobs:
#     title = job.find("p", class_="text-lg")
#     company = job.find("p", class_="text-blue-700")

#     print(title.text.strip() if title else "N/A")
#     print(company.text.strip() if company else "N/A")
#     print("---")from selenium import webdriver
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