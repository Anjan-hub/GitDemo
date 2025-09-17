from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

WebDriverWait(driver, 10).until(EC.alert_is_present())

driver.find_element(By.XPATH,"//button[@id='confirmBtn']").click()
time.sleep(5)
#driver.switch_to.alert.accept()
driver.switch_to.alert.dismiss()
time.sleep(4)

driver.close()