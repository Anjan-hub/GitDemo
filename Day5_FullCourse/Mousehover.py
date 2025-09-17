import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

# Path to your ChromeDriver
driver_path = r"C:\Anjan\Drivers\chromedriver-win64\chromedriver.exe"
serv_obj = Service(driver_path)
driver = webdriver.Chrome(service=serv_obj)
driver.get("https://www.jiocinema.com/sports")

time.sleep(5)

actions = ActionChains(driver)
more = driver.find_element(By.XPATH,"//*[@id='navItem-more']/div/button")
cricket = driver.find_element(By.XPATH,"//div[contains(text(),'Cricket')]")
actions.move_to_element(more).move_to_element(cricket).click().perform()

time.sleep(5)

# driver.find_element(By.XPATH,"//input[@name='username']").send_keys("Admin")
# driver.find_element(By.XPATH,"//input[@name='password']").send_keys("admin123")
# driver.find_element(By.XPATH,"//button[@type='submit']").click()