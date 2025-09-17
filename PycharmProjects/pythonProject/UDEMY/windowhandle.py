from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.implicitly_wait(5)
driver.find_element(By.PARTIAL_LINK_TEXT, ".Free Access to InterviewQues").click()
windowopen = driver.window_handles
driver.switch_to.window(windowopen[1])
email = driver.find_element(By.XPATH, "//p[contains(text(),'mentor@rahulshettyacademy.com')]").text
driver.switch_to.window(windowopen[0])
driver.find_element(By.ID, "#username").send_keys(email)
driver.find_element(By.NAME, "password").send_keys(email)
driver.find_element(By.ID, "#signInBtn").click()\

warning = driver.find_element(By.CLASS_NAME , ".alert alert-danger col-md-12")
print(warning)