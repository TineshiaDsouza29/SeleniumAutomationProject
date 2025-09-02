import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.chrome.service import Service  # Add this import

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

# Optional: Hide annoying iframes (ads)
driver.execute_script("""
    let ads = document.querySelectorAll('iframe');
    ads.forEach(ad => ad.style.display = 'none');
""")

# Alert Button
driver.find_element(By.ID, "alertButton").click()
time.sleep(3)
driver.switch_to.alert.accept()

# Timer Alert Button (Fix click with JS)
timer_alert = driver.find_element(By.ID, "timerAlertButton")
driver.execute_script("arguments[0].scrollIntoView(true);", timer_alert)
time.sleep(1)
driver.execute_script("arguments[0].click();", timer_alert)

WebDriverWait(driver, 10).until(EC.alert_is_present())
driver.switch_to.alert.accept()

# Confirm Alert
driver.find_element(By.ID, "confirmButton").click()
driver.switch_to.alert.dismiss()

# Check result
if "You selected Cancel" in driver.page_source:
    print("✅ Confirm alert dismissed successfully.")
else:
    print("⚠️ Unexpected result for confirm alert.")

# Prompt Alert
prompt_button = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].scrollIntoView(true);", prompt_button)
time.sleep(1)
driver.execute_script("arguments[0].click();", prompt_button)

WebDriverWait(driver, 5).until(EC.alert_is_present())
alert = driver.switch_to.alert
alert.send_keys("Anna")
alert.accept()

time.sleep(5)
driver.quit()