import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook  # 엑셀

# 워크북 생성성
wb = Workbook(write_only=True)
ws = wb.create_sheet()
ws.append(['지점 이름', '주소', '전화번호'])

# HTML 코드 받아오기
response = requests.get("https://workey.codeit.kr/orangebottle/index")

# BeautifulSoup 사용해서 HTML 코드정리
soup = BeautifulSoup(response.text, 'html.parser')

branch_tags = soup.select('div.branch')

for branch_tag in branch_tags:
    branch_name = branch_tag.select_one('p.city').get_text()
    address = branch_tag.select_one('p.address').get_text()
    phone_number = branch_tag.select_one('span.phoneNum').get_text()
    ws.append([branch_name, address, phone_number])


wb.save('오렌지_보틀.xlsx')