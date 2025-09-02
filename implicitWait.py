import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Set up Chrome driver using webdriver-manager
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Navigate to the website
driver.get("https://demoqa.com/accordian")
driver.maximize_window()

# Wait and click Section 1
btn1 = WebDriverWait(driver, 10).until(        # Wait up to 10 seconds until the element is clickable
    EC.element_to_be_clickable((By.ID, "section1Heading"))     # Locate by ID
)
btn1.click()      # Click the section header to expand it
time.sleep(2)

# Wait and click Section 2
btn2 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "section2Heading"))
)
btn2.click()
time.sleep(2)

# Click Section 3
btn3 = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "section3Heading"))
)
driver.execute_script("arguments[0].click();", btn3)
time.sleep(5)

# Close the browser
driver.quit()