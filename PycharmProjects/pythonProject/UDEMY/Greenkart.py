from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

list = ['Cucumber - 1 Kg', 'Raspberry - 1/4 Kg', 'Strawberry - 1/4 Kg']
list2= []
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys('ber')
time.sleep(2)
products = driver.find_elements(By.XPATH,'//div[@class="products"]/div')
count = len(products)
assert count>0
for product in products:
    product.find_element(By.XPATH,'./div/button').click()

vegetables=driver.find_elements(By.XPATH, "//div[@class='products']/div")
for vegetable in vegetables:
    list2.append(vegetable.find_element(By.XPATH, "h4").text)
print(list2)

assert list ==list2
driver.find_element(By.XPATH, '//img[@alt="Cart"]').click()
driver.find_element(By.XPATH, '//button[text()="PROCEED TO CHECKOUT"]').click()
driver.find_element(By.XPATH,'//input[@class="promoCode"]').send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, '.promoBtn').click()
wait = WebDriverWait(driver,8)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
Prices = driver.find_elements(By.XPATH,"//tbody/tr/td[5]")
sum = 0
for price in Prices:
    sum = sum + int(price.text)
print(sum)
total_amt = driver.find_element(By.CSS_SELECTOR, ".totAmt").text
print(total_amt)
assert sum == int(total_amt)

wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
discount_amt = driver.find_element(By.CSS_SELECTOR,".discountAmt").text
print(discount_amt)
assert discount_amt<total_amt
