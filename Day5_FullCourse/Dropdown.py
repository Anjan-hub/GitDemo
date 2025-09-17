from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://fs2.formsite.com/meherpavan/form2/index.html?1537702596407")

element = driver.find_element(By.ID,"RESULT_RadioButton-9")
drp = Select(element)
#drp.select_by_index(1)

#drp.select_by_value("Radio-1")

drp.select_by_visible_text("Evening")
print(len(drp.options))
all_options = drp.options
for option in all_options:
    print(option.text)
time.sleep(2)
