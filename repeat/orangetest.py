import requests
from bs4 import BeautifulSoup

# HTML 코드 받아오기
response = requests.get("https://workey.codeit.kr/orangebottle/index")

# BeautifulSoup 사용해서 HTML 코드 정리
soup = BeautifulSoup(response.text, 'html.parser')

# 전화번호는
# <span class="phoneNum">707-514-0033</span>

# "phoneNum" 클래스를 가진 span 태그 선택하기
phone_num_tags = soup.select('span.phoneNum')

phone_numbers = []

# 텍스트 추출해서 리스트에 추가하기
for tag in phone_num_tags:
    phone_numbers.append(tag.get_text())

print(phone_numbers)