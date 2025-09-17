from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.maximize_window()
driver.get("https://www.expedia.co.in/")

driver.find_element(By.XPATH,"//a[@aria-controls='search_form_product_selector_flights']").click()

#driver.find_element(By.XPATH,"//button[@data-stid='origin_select-dialog-trigger']").clear()
#driver.find_element(By.XPATH,"//button[@data-stid='origin_select-dialog-trigger']").send_keys("Bengaluru")
driver.find_element(By.CSS_SELECTOR,"button[data-stid='origin_select-dialog-trigger']").send_keys("Bengaluru")
#driver.find_element(By.XPATH,"//button[@data-stid='destination_select-dialog-trigger']").clear()
driver.find_element(By.XPATH,"//button[@data-stid='destination_select-dialog-trigger']").send_keys("Delhi")

driver.find_element(By.XPATH,"//button[@data-stid='destination_select-dialog-trigger']").clear()
driver.find_element(By.XPATH,"//button[@data-stid='destination_select-dialog-trigger']").send_keys("Delhi")

driver.find_element(By.XPATH,"//button[@data-stid='uitk-date-selector-input1-default']").clear()
driver.find_element(By.XPATH,"//button[@data-stid='uitk-date-selector-input1-default']").send_keys("7/1/2025 - 12/1/2025")

driver.find_element(By.ID,"search_button").click()

time.sleep(5)
