from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()  # 크롬 드라이버 생성
driver.implicitly_wait(3)


# 선거 웹사이트 접속
driver.get('http://info.nec.go.kr/main/main_load.xhtml')
sleep(2)

# '예비후보자' 마우스 호버
ul_element = driver.find_element(By.CLASS_NAME, 'gnblist')  # ul 태그 찾기
hover = ActionChains(driver).move_to_element(ul_element)  # ul 태그에 마우스 이동
hover.perform()  # 마우스 올리기 실행
sleep(3)

# 이후 해당 a 태그 클릭
target_link = driver.find_element(By.XPATH, "//ul[@class='sub_menu']//li/a[text()='예비후보자 명부']")
target_link.click()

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
