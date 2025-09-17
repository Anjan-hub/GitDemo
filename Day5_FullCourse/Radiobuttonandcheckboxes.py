from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

ser_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=ser_obj)
driver.get("https://fs2.formsite.com/meherpavan/form2/index.html?1537702596407")

status = driver.find_element(By.ID,"RESULT_RadioButton-7_0").is_selected()
print(status)

driver.find_element(By.XPATH,"//label[text()='Male']").click()
status1 = driver.find_element(By.ID,"RESULT_RadioButton-7_0").is_selected()
driver.find_element(By.XPATH,"//label[text()='Sunday']").click()
driver.find_element(By.XPATH,"//label[text()='Saturday']").is_selected()
driver.find_element(By.XPATH,"//label[text()='Saturday']").click()
print(driver.find_element(By.XPATH,"//label[text()='Saturday']").is_selected())
time.sleep(5)
# driver.find_element(By.CSS_SELECTOR,"[value = CheckBox-6]").click()
#
# status = driver.find_element(By.ID,"RESULT_CheckBox-8_6").is_selected()
print(status1)
#
# status = driver.find_element(By.ID,"RESULT_CheckBox-8_4").is_selected()
# print(status)