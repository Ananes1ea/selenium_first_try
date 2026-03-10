from selenium import webdriver
from selenium.webdriver.common.by import By
import time 

link = "http://suninjuly.github.io/registration2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    input1 = browser.find_element(By.CSS_SELECTOR, ".first_block .first_class input")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.CSS_SELECTOR, ".first_block .second_class input")
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.CSS_SELECTOR, ".first_block .third_class input")
    input3.send_keys("papadurupapapa@gmail.gmail")
    input4 = browser.find_element(By.CSS_SELECTOR, ".second_block .first_class input")
    input4.send_keys("899999999999")
    input5 = browser.find_element(By.CSS_SELECTOR, ".second_block .second_class input")
    input5.send_keys("chechnya na svyazi")
    button = browser.find_element(By.CLASS_NAME, "btn-default")
    button.click()

finally:
    time.sleep(30)
    browser.quit()