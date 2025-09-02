import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Set up Chrome driver with Service
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open the website
driver.get("https://demoqa.com/text-box")
driver.maximize_window()

# Interact with the form
driver.find_element(By.ID, "userName").send_keys("Anna")

# Print page info
print(driver.title)
print(driver.current_url)

# Wait for 2 seconds before closing
time.sleep(5)

# Optional: Close browser after delay
driver.quit()