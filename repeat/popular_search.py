import requests
from bs4 import BeautifulSoup

response = requests.get("https://workey.codeit.kr/music/index")

soup = BeautifulSoup(response.text, 'html.parser')

popular_searches = []

for tag in soup.select('ul.rank__order li'):
    search_word = list(tag.stripped_strings)[2]
    popular_searches.append(search_word)

print(popular_searches)