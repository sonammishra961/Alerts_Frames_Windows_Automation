from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
alert = driver.switch_to.alert
print(alert.text)
alert.accept()
time.sleep(2)

driver.get("https://the-internet.herokuapp.com/iframe")
driver.switch_to.frame("mce_0_ifr")
editor = driver.find_element(By.ID, "tinymce")
editor.clear()
editor.send_keys("Handling frames using Selenium")
driver.switch_to.default_content()
time.sleep(2)

driver.get("https://the-internet.herokuapp.com/windows")
driver.find_element(By.LINK_TEXT, "Click Here").click()

parent = driver.current_window_handle
for window in driver.window_handles:
    if window != parent:
        driver.switch_to.window(window)
        print(driver.find_element(By.TAG_NAME, "h3").text)
        driver.close()

driver.switch_to.window(parent)
driver.quit()
