import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PageObjects.Check_Out_Confirmation import Check_Out_Confirmation
from PageObjects.ShopPage import ShopPage


def test_e2e(browserInstance):
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    driver.maximize_window()
    shop_page = ShopPage(driver)
    print(shop_page.getTitle())
    shop_page.add_product_to_cart("Blackberry")
    shop_page.goToCart()
    checkout_page = Check_Out_Confirmation(driver)
    print(checkout_page.getTitle())
    checkout_page.checkout()
    checkout_page.enter_delivery_address("Ind")
    checkout_page.validate_message()








