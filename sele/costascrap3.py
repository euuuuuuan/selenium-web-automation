from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import Workbook

wb = Workbook(write_only=True)
ws = wb.create_sheet()
ws.append(['이미지 주소', '내용', '해시태그', '좋아요 수', '댓글 수'])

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

    # 나머지 정보 가져오기
    content = driver.find_element(by=By.CSS_SELECTOR, value='.content__text').text.strip()
    hashtags = driver.find_element(by=By.CSS_SELECTOR, value='.content__tag-cover').text.strip()
    like_count = driver.find_element(by=By.CSS_SELECTOR, value='.content__like-count').text.strip()
    comment_count = driver.find_element(by=By.CSS_SELECTOR, value='.content__comment-count').text.strip()
    ws.append([image_url, content, hashtags, like_count, comment_count])

    # 닫기 버튼 클릭
    close_btn =driver.find_element(by=By.CSS_SELECTOR, value='.close-btn')
    close_btn.click()
    sleep(2)

main_page = driver.page_source
driver.quit()


wb.save('코스타그램.xlsx')