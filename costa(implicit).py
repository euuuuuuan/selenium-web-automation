from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
#driver.implicitly_wait(3) # 웹사이트 페이지 로딩이 완료되기까지 몇초를 기다리겠다
wait = WebDriverWait(driver, 3)

driver.get('https://workey.codeit.kr/costagram')
#sleep(1) # 웹페이지가 코드가 로드되거나 바뀌는 부분 뒤의 부분분
#driver.find_element(by=By.CSS_SELECTOR, value='.top-nav__login-link').click()
login_link = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.top-nav__login-link')))
login_link.click()

#driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-input').send_keys('codeit')
id_box = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.login-container__login-input')))
id_box.send_keys('codeit')

#driver.find_element(by=By.CSS_SELECTOR, value='.login-container__password-input').send_keys('datascience')
pw_box = WebDriverWait(driver, 3).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.login-container__password-input')))
pw_box.send_keys('datascience')

#driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-button').click()
# .click()은 클릭 명령어 .send_keys() 입력하고 싶은 값 명령어
login_button = WebDriverWait(driver, 3).until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.login-container__login-button')))
login_button.click()

sleep(5)
driver.quit()
