import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Setup driver using Service object
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open webpage
driver.get("https://demoqa.com/text-box")
driver.maximize_window()

# Fill the form
driver.find_element(By.ID, "userName").send_keys("Anna James")
driver.find_element(By.ID, "userEmail").send_keys("Annajames@gmail.com")
driver.find_element(By.ID, "currentAddress").send_keys("USA")
driver.find_element(By.ID, "permanentAddress").send_keys("Same as Above")

# Click submit
driver.find_element(By.ID, "submit").click()

# Wait for 5 seconds to see result
time.sleep(5)

# Close browser
driver.quit()