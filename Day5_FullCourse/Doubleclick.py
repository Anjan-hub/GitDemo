from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time


driver_path = r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)
driver = webdriver.Chrome(service = serv_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(4)
actions = ActionChains(driver)
ele = driver.find_element(By.XPATH,"//button[@ondblclick='myFunction1()']")
actions.double_click(ele).perform()
time.sleep(4)

driver.quit()