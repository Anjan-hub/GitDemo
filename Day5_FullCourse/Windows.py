from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
# serv_obj = Service(r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe")
#
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Windows.html")
driver.find_element(By.XPATH,"//*[@id='Tabbed']/a").click()
time.sleep(5)
print(driver.current_window_handle)
handles = driver.window_handles
for handle in handles:
    driver.switch_to.window(handle)
    print(driver.title)
    # if driver.title=="Frames & windows":
    #     driver.close()
    if driver.title == "Selenium":
        driver.close()
    time.sleep(7)
    driver.quit()