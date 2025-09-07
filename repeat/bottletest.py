import requests
from bs4 import BeautifulSoup

response = requests.get("https://workey.codeit.kr/orangebottle/index")
page = response.text

soup = BeautifulSoup(page, 'html.parser')

branch_infos = []

branch_tags = soup.select('div.branch')

for branch_tag in branch_tags:
    branch_name = branch_tag.select_one('p.city').get_text()
    address = branch_tag.select_one('p.address').get_text()
    phone_number = branch_tag.select_one('span.phoneNum').get_text()
    branch_infos.append([branch_name, address, phone_number])


print(branch_infos)

