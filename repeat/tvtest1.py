import requests
from bs4 import BeautifulSoup


response = requests.get("https://workey.codeit.kr/ratings/index")
rating_page = response.text

soup = BeautifulSoup(rating_page, 'html.parser')  # parser는 정리해주는 툴툴

td_tags = soup.select('td')[:4]

for tag in td_tags:
    print(tag.get_text())
    

# program_title_tags = soup.select('td.program')

# program_titles = []

# for tag in program_title_tags:
#     program_titles.append(tag.get_text())

# print(program_titles)

#print(soup.select_one('td.program'))
# select_one은 태그를 리스트에 담지않고 리턴한다.
# 해당하는 자료중 맨 위에있는 것만 불러옴

# td 태그이면서 클래스이름이 program
# title 태그만 가져온다.(html.parser를 통해 html 코드를 정리해주었기에 가능)
# prettify 탭같은 공백을 넣어줘서 가독성 확보