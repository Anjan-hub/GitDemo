import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"Shop").click()
# driver.find_element(By.XPATH, "//a[text()='Shop']").click()
mobiles = driver.find_elements(By.XPATH, "//div[@class='card h-100']")
count = len(mobiles)
assert count > 0
for mobile in mobiles:
    m_name = mobile.find_element(By.XPATH, "div/h4/a").text
    if m_name == "Blackberry":
        mobile.find_element(By.XPATH,"div/button").click()

driver.find_element(By.CSS_SELECTOR, ".btn-primary").click()
driver.find_element(By.CSS_SELECTOR, ".btn-success").click()
driver.find_element(By.ID,"country").send_keys('Ind')
wait = WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))
driver.find_element(By.LINK_TEXT,"India").click()
driver.find_element(By.CSS_SELECTOR, ".btn-success.btn-lg").click()
alert_message = driver.find_element(By.XPATH, "//div[@class='alert alert-success alert-dismissible']").text
print(alert_message)
assert "Success! Thank you!" in alert_message
                           






