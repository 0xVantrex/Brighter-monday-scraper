import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# configure chrome options
options = Options()
options.binary_location = "/usr/bin/chromium"
options.add_argument("--no-sandbox")
options.add_argument("--headless") # run in background
options.add_argument("--disable-dev-shm-usage")

# Initialize Driver
driver = webdriver.Chrome(options=options)

try:    
    # navigate to the target URL
    url = "https://www.brightermonday.co.ke/jobs"
    driver.get(url)

    #Use explicit wait to ensure elements load before searching
    wait = WebDriverWait(driver, 10)

    #Locate all job container cards using your data-cy attribute
    job_cards_selector = "[data-cy='listing-cards-components']"
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, job_cards_selector)))

    jobs = driver.find_elements(By.CSS_SELECTOR, job_cards_selector)
    print(f"Found {len(jobs)} jobs\n" + "="*30)

    for job in jobs:
        try:
            #safer fallback: Extract text using relative structural selectors
            # If Tailwind classes change, anchor to standard structural elements like 'a' links
            title_element = job.find_element(By.CSS_SELECTOR, "a.text-lg, h2, p.text-lg")
            company_element = job.find_element(By.CSS_SELECTOR, "p.text-blue-700, p.text-sm")

            title =title_element.text.strip()
            company = company_element.text.strip()

            if title:
                print(f"Title: {title}")
                print(f"Company: {company}")
                print("---")
        except Exception as inner_error:
            #Printthe error for debugging instead of silently passing
            print(f"[Element Error] Skipping an item: {inner_error}")
except Exception as main_error:
    print(f"[Driver Error] Execution failed: {main_error}")

finally:
    #Ensure browser always closes to prevent zombie processes
    driver.quit()
