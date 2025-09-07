from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get('https://workey.codeit.kr/costagram')
sleep(3)

# 로그인
driver.find_element(by=By.CSS_SELECTOR, value='.top-nav__login-link').click()
sleep(1)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-input').send_keys('codeit')
sleep(1)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__password-input').send_keys('datascience')
sleep(2)
driver.find_element(by=By.CSS_SELECTOR, value='.login-container__login-button').click()

# 현재 scrollHeight 가져오기
last_height = driver.execute_script('return document.body.scrollHeight')

while True:
    # scrollHeight까지 스크롤
    driver.execute_script('window.scrollTo(0, document.body.scrollHeight)')

    # 새로운 내용 로딩될 때까지 기다림
    sleep(1)

    # 새로운 내용 로딩됐는지 확인
    new_height = driver.execute_script('return document.body.scrollHeight')
    if new_height == last_height:
        break
    last_height = new_height


# 모든 썸네일 요소 가져오기
posts = driver.find_elements(by=By.CSS_SELECTOR, value='.post-list__post')

image_urls = []

for post in posts:
    # 썸네일 클릭
    post.click()
    sleep(2)

    # 이미지 주소 가져오기
    style_attr = driver.find_element(by=By.CSS_SELECTOR, value='.post-container__image').get_attribute('style')
    image_path = style_attr.split('"')[1]
    image_url = 'https://workey.codeit.kr' + image_path
    image_urls.append(image_url)

    # 닫기 버튼 클릭
    close_btn =driver.find_element(by=By.CSS_SELECTOR, value='.close-btn')
    close_btn.click()
    sleep(2)

driver.quit()

for i in range(len(image_urls)):
    image_url = image_urls[i]
    response = requests.get(image_url)
    filename = f'image{i}.jpg'
    with open(filename, 'wb+') as f:
        f.write(response.content)