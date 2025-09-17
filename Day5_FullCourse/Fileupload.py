from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver_path = r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)
driver = webdriver.Chrome(service=serv_obj)
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(5)
driver.find_element(By.XPATH,"//input[@id='singleFileInput']").send_keys("C:/Anjan/Image.pdf")
time.sleep(10)