from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://seleniumpractise.blogspot.com/")
driver.maximize_window()

rows = len(driver.find_elements(By.XPATH,"//table/tbody/tr"))
cols = len(driver.find_elements(By.XPATH,"//table/tbody/tr[1]/th"))
#rows = len(driver.find_elements(By.XPATH,"//*[@id='customers']/tbody/tr[]"))
print(rows)
print(cols)
for r in range(2,rows+1):
    for c in range(2,cols+1):
      #value=driver.find_element(By.XPATH,"//table/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
      value = driver.find_element(By.XPATH,"//table/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
      print(value,end='  ')
      print()
