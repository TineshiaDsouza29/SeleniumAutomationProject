import time
from selenium import webdriver                                          #control web browser using code
from selenium.webdriver.chrome.service import Service                   #It helps Selenium find and use the ChromeDriver file correctly.
from webdriver_manager.chrome import ChromeDriverManager                #It downloads the correct driver for Chrome automatically

# Create a Service object using ChromeDriverManager
service = Service(ChromeDriverManager().install())                     #Downloads the correct ChromeDriver and gives its path and Wraps that path so Selenium knows how to use it.

# Pass the service to webdriver.Chrome
driver = webdriver.Chrome(service=service)                             #This starts a new Chrome browser using the driver we just set up.

# Open the URL
driver.get("https://www.facebook.com/")
time.sleep(5)

# Close the browser (optional)
driver.quit()

