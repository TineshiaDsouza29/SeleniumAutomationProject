import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demoqa.com/browser-windows")
driver.maximize_window()

# 1. Click on "New Tab" button
driver.find_element(By.ID, "tabButton").click()
time.sleep(2)
driver.switch_to.window(driver.window_handles[1])
assert "This is a sample page" in driver.page_source
driver.close()

# Switch back to main window
driver.switch_to.window(driver.window_handles[0])

# 2. Click on "New Window" button
driver.find_element(By.ID, "windowButton").click()
time.sleep(2)
driver.switch_to.window(driver.window_handles[1])  # Index will now be 1 after closing tab above
assert "This is a sample page" in driver.page_source
driver.close()

# Switch back to main window
driver.switch_to.window(driver.window_handles[0])

# 3. Click on "New Window Message" button
driver.find_element(By.ID, "messageWindowButton").click()
time.sleep(2)
driver.switch_to.window(driver.window_handles[1])

# Cannot assert text here because message window uses document.write and doesn't load standard DOM
# So we just pause and close it
driver.close()

# Back to main window
driver.switch_to.window(driver.window_handles[0])

print("The End ....")

# Cleanup
driver.quit()