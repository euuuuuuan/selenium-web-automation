import requests
from bs4 import BeautifulSoup

response = requests.get("https://workey.codeit.kr/music")
music_page = response.text

soup = BeautifulSoup(music_page, 'html.parser')

popular_artists = []

# 첫번째 방법
# for tag in soup.select('ul.popular__order li'):
#     popular_artists.append(tag.get_text().strip())

# print(popular_artists)

# 두번째 방법
for tag in soup.select('ul.popular__order li'):
    popular_artists.append(list(tag.stripped_strings)[1]) # 텍스트 앞 뒤 공백을 제거

print(popular_artists)