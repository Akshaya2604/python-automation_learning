from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver=webdriver.Chrome()
driver.get("http://www.rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
suggestions=driver.find_element(By.CSS_SELECTOR,"input[id='autosuggest']").send_keys("ind")
time.sleep(2)
countries=driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
print(len(countries))

for country in countries:
    if country.text=="India":
        country.click()
        break

