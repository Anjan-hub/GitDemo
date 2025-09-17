from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains
import time

driver_path = r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)

driver = webdriver.Chrome(service=serv_obj)

driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
actions = ActionChains(driver)

button = driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")

actions.context_click(button).perform()

time.sleep(10)
