import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.select import Select
from webdriver_manager.chrome import ChromeDriverManager

# Set up ChromeDriver using WebDriver Manager
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

# Fill form fields
driver.find_element(By.ID, "firstName").clear()
driver.find_element(By.ID, "firstName").send_keys("Anna")

driver.find_element(By.ID, "lastName").clear()
driver.find_element(By.ID, "lastName").send_keys("James")

driver.find_element(By.ID, "userEmail").clear()
driver.find_element(By.ID, "userEmail").send_keys("Annajames@gmail.com")

# Gender radio button (Female)
driver.find_element(By.XPATH, "//label[@for='gender-radio-2']").click()

# Mobile number
driver.find_element(By.ID, "userNumber").clear()
driver.find_element(By.ID, "userNumber").send_keys("03322830878")

# Date of Birth
date_input = driver.find_element(By.ID, "dateOfBirthInput")
driver.execute_script("arguments[0].click()", date_input)
time.sleep(1)

#select Date of birth
driver.find_element(By.CLASS_NAME, "react-datepicker__month-select").send_keys("May")
driver.find_element(By.CLASS_NAME, "react-datepicker__year-select").send_keys("2000")
driver.find_element(By.XPATH, "//div[contains(@class,'react-datepicker__day--015')]").click()

# Subject
subject_input = driver.find_element(By.ID, "subjectsInput")
subject_input.send_keys("English")
subject_input.send_keys(Keys.ENTER)

# Hobby checkbox (e.g., Reading)
hobby_checkbox = driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-2']")
driver.execute_script("arguments[0].click()", hobby_checkbox)

# Upload Picture
driver.find_element(By.ID, "uploadPicture").send_keys(r"C:\Users\T L S\Desktop\picture.jpg")

# Address
driver.find_element(By.ID, "currentAddress").send_keys("USA")

# State selection
driver.execute_script("window.scrollBy(0, 200);")
state_dropdown = driver.find_element(By.ID, "react-select-3-input")
state_dropdown.send_keys("NCR")
state_dropdown.send_keys(Keys.ENTER)
time.sleep(1)

# City selection
city_dropdown = driver.find_element(By.ID, "react-select-4-input")
city_dropdown.send_keys("Newyork")
city_dropdown.send_keys(Keys.ENTER)

# Submit
submit_button = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].click()", submit_button)

# Wait to see the result then quit
time.sleep(5)
driver.quit()