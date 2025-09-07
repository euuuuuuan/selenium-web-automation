from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(3)
# 웹사이트 로딩될때까지 시간 기다리기 (셀레니움 코드 전체에 적용)

driver.get('https://workey.codeit.kr/costagram')
sleep(1)
driver.find_element(by=By.CSS_SELECTOR, value='.top-nav__login-link').click()
sleep(2)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-input').send_keys('codeit')
sleep(1)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__password-input').send_keys('datascience')
sleep(2)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-button').click()



sleep(3)

driver.quit()