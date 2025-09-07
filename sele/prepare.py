# 라이브러리 임포트
from time import sleep

from selenium import webdriver

# 크롬 드라이버 생성
driver = webdriver.Chrome()

# 사이트 접속하기
driver.get('https://www.google.com/')

# 5초 기다리기
sleep(5)

# 크롬 드라이버 종료
driver.quit()