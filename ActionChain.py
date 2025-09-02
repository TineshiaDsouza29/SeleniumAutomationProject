import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

# Setup Chrome with Service object (recommended in latest Selenium)
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

# Open URL
driver.get("https://demoqa.com/selectable")
driver.maximize_window()

# Create ActionChains instance
action = ActionChains(driver)

# Interact with vertical list
btn1 = driver.find_element(By.XPATH, "//*[@id='verticalListContainer']/li[1]")
btn2 = driver.find_element(By.XPATH, "//*[@id='verticalListContainer']/li[2]")
btn3 = driver.find_element(By.XPATH, "//*[@id='verticalListContainer']/li[3]")
btn4 = driver.find_element(By.XPATH, "//*[@id='verticalListContainer']/li[4]")

# Click each item
for btn in [btn1, btn2, btn3, btn4]:
    action.click(btn).perform()
    time.sleep(1)

# Switch to Grid tab
grid_tab = driver.find_element(By.ID, "demo-tab-grid")
grid_tab.click()
time.sleep(2)

# Interact with grid list
box1 = driver.find_element(By.XPATH, "//*[@id='row1']/li[1]")
box5 = driver.find_element(By.XPATH, "//*[@id='row2']/li[2]")
box9 = driver.find_element(By.XPATH, "//*[@id='row3']/li[3]")

for box in [box1, box5, box9]:
    action.click(box).perform()
    time.sleep(1)

# Close browser
driver.quit()