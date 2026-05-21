from asyncio import wait

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep

#Explicit wait Import
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By


#Launch Chrome Browser
driver = webdriver.Chrome (service=Service(ChromeDriverManager().install()))

#open website
driver.get("https://172.24.112.103:8063/Authentication/Login")
sleep(10)
# driver.implicitly_wait(5)

#Maximize browser
driver.maximize_window()
sleep(15)
driver.implicitly_wait(10)

#Create Explicit wait object
wait = WebDriverWait(driver, 10)

#Wait untill body tag is visible
wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@id='txtUsername']"))).send_keys("SuperAdmin")

wait.until(EC.visibility_of_element_located(
    (By.XPATH, "//input[@id='txtPassword']"))).send_keys("Admin@123")


print("Website opened successfully")

