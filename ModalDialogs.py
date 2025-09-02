import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

# Setup ChromeDriver
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

# Go to the modal dialog page
driver.get("https://demoqa.com/modal-dialogs")  # NOTE: Correct page URL
driver.maximize_window()

time.sleep(2)  # Allow time to load sidebar

# Locate Main Menu and Sub Menu using valid XPath
MainMenu = driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div/div[1]')
SubMenu = driver.find_element(By.ID, "item-0")

# Perform actions
action = ActionChains(driver)
action.move_to_element(MainMenu).click().perform()
time.sleep(1)
action.move_to_element(SubMenu).click().perform()

print("THE END")
time.sleep(6)

driver.quit()