import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Set up driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demoqa.com/frames")
driver.maximize_window()

# Switch to frame1 and verify content
driver.switch_to.frame("frame1")
assert "This is a sample page" in driver.page_source
driver.switch_to.default_content()
time.sleep(2)
print("frame1 executed successfully")

# Scroll down to make frame2 visible
driver.execute_script("window.scrollTo(6, 500)")
time.sleep(2)

# Switch to frame2 and verify content
driver.switch_to.frame("frame2")
assert "This is a sample page" in driver.page_source
time.sleep(2)