from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()
print(driver.title)

driver.get("https://www.pavantestingtools.com/")
time.sleep(5)
print(driver.title)

driver.back()
time.sleep(5)
print(driver.title)

driver.forward()
time.sleep(5)
print(driver.title)