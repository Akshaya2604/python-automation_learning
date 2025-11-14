from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.facebook.com")
driver.maximize_window()
print(driver.title)
time.sleep(5)
driver.quit()
