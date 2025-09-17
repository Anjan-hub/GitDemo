from selenium import webdriver
from selenium.webdriver.chrome.service import Service

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)
driver.get("https://login.lnw.com/")
assert "Light & Wonder - Sign In" in driver.title
