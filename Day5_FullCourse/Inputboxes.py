from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


ser_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=ser_obj)
driver.get("https://fs2.formsite.com/meherpavan/form2/index.html?1537702596407")

radio_buttons = driver.find_elements(By.CLASS_NAME,"text_field")

print(len(radio_buttons))
status = driver.find_element(By.ID,"RESULT_TextField-1").is_displayed()
print(status)

driver.find_element(By.ID,"RESULT_TextField-1").send_keys("Anjan")
time.sleep(2)

driver.find_element(By.ID,"RESULT_TextField-2").send_keys("Shankar")
time.sleep(2)
driver.find_element(By.ID,"RESULT_TextField-3").send_keys("6362943983")
time.sleep(2)
# driver.find_element(By.ID,"RESULT_TextField-4").send_keys("INDIA")
# time.sleep(2)
# driver.find_element(By.ID,"RESULT_TextField-5").send_keys("hgfd")
# time.sleep(2)
driver.find_element(By.ID,"RESULT_TextField-6").send_keys("ashankr2@lnw.com")
time.sleep(2)
#driver.find_element(By.XPATH,"//input[@id='RESULT_RadioButton-7_0']").click()
driver.find_element(By.XPATH,"//label[text()='Male']").click()
#WebDriverWait(driver, 40).until(EC.element_to_be_clickable((By.XPATH, "//label[text()='Male']"))).click()
time.sleep(20)