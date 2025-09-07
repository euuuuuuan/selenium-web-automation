
#import requests
#from bs4 import BeautifulSoup
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

# HTML 코드 받아오기
#response = requests.get("https://workey.codeit.kr/orangebottle/index")

# BeautifulSoup 사용해서 HTML 코드 정리
#soup = BeautifulSoup(response.text, 'html.parser')

driver = webdriver.Chrome()
driver.implicitly_wait(3) # 웹사이트 페이지 로딩이 완료되기까지 몇초를 기다리겠다

driver.get('https://workey.codeit.kr/orangebottle/index')
sleep(1) # 에러가 발생할 수 있는 웹페이지가 코드가 로드되거나 바뀌는 부분 뒤의 부분

branch_infos = []

# 모든 지점에 대한 태그 가져오기
branch_tags = driver.find_elements(by=By.CSS_SELECTOR, value='div.branch')

for branch_tag in branch_tags:
    # 각 태그에서 지점 이름, 전화번호 가져오기
    branch_name = branch_tag.find_element(by=By.CSS_SELECTOR, value='p.city').text.strip()
    address = branch_tag.find_element(by=By.CSS_SELECTOR, value='p.address').text.strip()
    phone_number = branch_tag.find_element(by=By.CSS_SELECTOR, value='span.phoneNum').text.strip()
    branch_infos.append([branch_name, address, phone_number])

#driver.quit()

# 출력 코드
print(branch_infos)
