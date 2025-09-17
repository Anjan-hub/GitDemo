from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time


ser_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=ser_obj)

driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()
driver.find_element(By.XPATH,"//*[@id='Tabbed']/a/button").click()

print(driver.title)

print(driver.title)
print(driver.title)
print(driver.current_url)

time.sleep(5)

driver.close()