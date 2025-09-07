import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://sg.sbiz.or.kr/')
driver.maximize_window()
driver.implicitly_wait(20)
time.sleep(5)
