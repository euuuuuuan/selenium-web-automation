import requests
from bs4 import BeautifulSoup

response = requests.get("https://workey.codeit.kr/ratings/index")
rating_page = response.text

soup = BeautifulSoup(rating_page, 'html.parser')

#print(soup.select_one('img')['src'])
print(soup.select_one('img').attrs) # 사전형태로 출력