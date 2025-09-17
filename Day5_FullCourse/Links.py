import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://www.jiocinema.com/sports")
time.sleep(5)
links = driver.find_elements(By.TAG_NAME,"a")

print(len(links))

# for link in links:
#     print(link.text)
driver.find_element(By.PARTIAL_LINK_TEXT,"Movi").click()

time.sleep(10)