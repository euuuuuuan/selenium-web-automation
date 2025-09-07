from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from openpyxl import Workbook

wb = Workbook(write_only=True)
ws = wb.create_sheet()
ws.append(['선거구명', '소속 정당명', '사진 링크', '성명(한자)', '성별', '생년월일(연령)', '주소', '직업', '학력', '경력', '전과기록유무(건수)', '등록일자'])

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
guro_city = driver.find_element(by=By.CSS_SELECTOR, value='#table01')

for guro_cities in guro_city:
    sgg_name = guro_city.find_element(by=By.CSS_SELECTOR, value='firstTd').text
    gd_name = guro_city.find_element(By.XPATH, "//tr/td[@class='firstTd']/following-sibling::td[1]").text
    img_links =
    name = guro_city.find_element(by=By.CSS_SELECTOR, value="alignC").text
    gender =
    birth =
    address = 
    job = 
    edu =
    career =
    crime = 
    enroll =



# 웹 드라이버 종료
driver.quit()

# 엑셀 저장
wb.save('구로구의원.xlsx')
