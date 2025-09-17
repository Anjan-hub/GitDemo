import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Path to your ChromeDriver
driver_path = r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)

# Initialize the WebDriver
driver = webdriver.Chrome(service=serv_obj)

# Proceed with your code
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(5)
driver.find_element(By.XPATH, "//input[@name='username']").send_keys("Admin")
driver.find_element(By.XPATH, "//input[@name='password']").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
