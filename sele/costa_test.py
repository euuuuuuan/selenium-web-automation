from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

# 웹 드라이버 실행
driver = webdriver.Chrome()
driver.implicitly_wait(5)

driver.get('https://workey.codeit.kr/costagram')
sleep(3)

# 로그인
driver.find_element(By.CSS_SELECTOR, '.top-nav__login-link').click()
sleep(1)

driver.find_element(By.CSS_SELECTOR, '.login-container__login-input').send_keys('codeit')
driver.find_element(By.CSS_SELECTOR, '.login-container__password-input').send_keys('datascience')
sleep(1)

driver.find_element(By.CSS_SELECTOR, '.login-container__login-button').click()
sleep(3)

# 페이지 끝까지 스크롤하여 모든 포스트 로드
last_height = driver.execute_script("return document.body.scrollHeight")

while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    sleep(1)

    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height

# 포스트 인덱스를 사용하여 하나씩 클릭하고 닫기
index = 0  

while True:
    # 현재 모든 포스트 다시 가져오기
    posts = driver.find_elements(By.CSS_SELECTOR, '.post-list__post')

    # 인덱스가 리스트 길이를 초과하면 종료
    if index >= len(posts):
        break

    try:
        # 현재 포스트 클릭
        posts[index].click()
        sleep(2)  # 이미지와 정보가 로드될 시간을 줌

        # 닫기 버튼 클릭
        close_btn = driver.find_element(By.CSS_SELECTOR, '.close-btn')
        close_btn.click()
        sleep(1)  # 닫힌 후 UI가 안정될 시간을 줌

        # 다음 포스트로 이동
        index += 1

    except Exception as e:
        print(f"⚠️ 오류 발생: {e}")
        break  # 예외 발생 시 루프 종료

# 드라이버 종료
driver.quit()
