from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://login.lnw.com/")

driver.find_element(By.CSS_SELECTOR,"#okta-signin-username").send_keys("Ashankar2@lnw.com")
driver.find_element(By.CSS_SELECTOR,"#okta-signin-password").send_keys("Finance@25")
#checkbox = driver.find_element(By.XPATH,"//*[@id='input55']")
#print(checkbox.is_selected())
#checkbox.click()//*[@id="form63"]/div[2]/input
#print(checkbox.is_selected())
driver.find_element(By.XPATH,"//input[@id='okta-signin-submit']").click()
#driver.find_element(By.XPATH,"//*[@id='form63']/div[2]/input").click()
#driver.find_element(By.XPATH,"//*[@id='input80']").click()
time.sleep(60)

