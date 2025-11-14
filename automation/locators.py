from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver=webdriver.Chrome()
driver.get("http://www.rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

driver.find_element(By.NAME,"name").send_keys("hello")
driver.find_element(By.NAME,"email").send_keys("hello@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("helloworld")
driver.find_element(By.ID,"exampleCheck1").click()
#for creating xpath locator --> //tagname[@attribute='value']
#for creating css locator --> tagname[attribute='value']
#time.sleep(5)
#driver.find_element(By.CSS_SELECTOR,"select[id='exampleFormControlSelect1']").click()
#driver.find_element(By.XPATH,"//option[text()='Female']").click()
dropdown=Select(driver.find_element(By.CSS_SELECTOR,"select[id='exampleFormControlSelect1']"))
dropdown.select_by_index(1)
time.sleep(2)
dropdown.select_by_visible_text("Male")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"input[id='inlineRadio2']").click()
driver.find_element(By.NAME,"bday").send_keys("10-10-2020")
driver.find_element(By.CSS_SELECTOR,"input[type='submit']").click()
message=driver.find_element(By.CSS_SELECTOR,"div[class*='alert-success']").text
assert "Success" in message
print(message)
time.sleep(5)