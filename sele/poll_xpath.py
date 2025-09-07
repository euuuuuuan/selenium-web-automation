from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()  # 크롬 드라이버 생성
driver.implicitly_wait(3)


# 선거 웹사이트 접속
driver.get('http://info.nec.go.kr/main/main_load.xhtml')
sleep(2)


# '예비후보자' -> "예비후보자 명부" 탭 클릭
driver.find_element(by=By.CSS_SELECTOR, value='a.m_PC').click()
sleep(2)

# 방법1: 'selSubmu' 클래스를 가진 ul 태그 안에서 '예비후보자 명부'라는 텍스트를 가진 a 태그 클릭
target_link = driver.find_element(By.XPATH, "//ul[@class='selSubmu']//li/a[text()='예비후보자 명부']")
target_link.click()
sleep(2)

# 방법2: 차일드식 방법
# target_link = driver.find_element(By.CSS_SELECTOR, "ul.selSubmu li:nth-child(2) a")
# target_link.click()

# '구시군의 장선거'탭 클릭
driver.find_element(by=By.CSS_SELECTOR, value='#electionId4').click()
sleep(2)

# 서울특별시 선택
city_code_select = Select(driver.find_element(by=By.CSS_SELECTOR, value='#cityCode'))
city_code_select.select_by_visible_text('서울특별시')
sleep(2)

# 구로구 선택
sgg_city_code_select = Select(driver.find_element(by=By.CSS_SELECTOR, value='#sggCityCode'))
sgg_city_code_select.select_by_visible_text('구로구')
sleep(2)

# '검색'버튼 클릭
driver.find_element(by=By.CSS_SELECTOR, value='#spanSubmit').click()
sleep(2)

# 필요한 국회의원 정보 가져오기
driver.find_element(by=By.CSS_SELECTOR, value='.dt_down').click()
sleep(5)

# 웹 드라이버 종료
driver.quit()
