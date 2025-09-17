from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.get("https://www.worldometers.info/geography/how-many-countries-are-there-in-the-world/")
driver.maximize_window()
time.sleep(5)
#driver.execute_script("window.scrollby(0,1000)","")
# flag =driver.find_element(By.XPATH,"//*[@id='example2']/tbody/tr[1]/td[2]/a")
# driver.execute_script("arguments[0].scrollIntoview();",flag)

driver.execute_script("window.scrollby(0,document.body.scrollheight)")