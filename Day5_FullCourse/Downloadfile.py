from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

chromeoptions = Options()
#
# chromeoptions.add_experimental_option("prefs",("downl"))
driver_path =  r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://demo.automationtesting.in/FileDownload.html")
time.sleep(2)
driver.find_element(By.ID,"textbox").send_keys("dsxfghj")
driver.find_element(By.ID,"createTxt").click()
driver.find_element(By.ID,"link-to-download").click()

driver.find_element(By.ID,"pdfbox").send_keys("dsxfghj")
driver.find_element(By.ID,"createPdf").click()
driver.find_element(By.ID,"pdf-link-to-download").click()
time.sleep(100)

driver.quit()

