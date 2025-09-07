import requests
from bs4 import BeautifulSoup
from openpyxl import Workbook  # 엑셀

wb = Workbook(write_only=True)

for year in range(2010, 2019):  # 2010년부터 2018년
    ws = wb.create_sheet("{}년".format(year))
    ws.append(['기간', '순위', '채널', '프로그램', '시청률'])

    for month in range(1, 13):  # 1 ~ 12
        for weekIndex in range(0, 5):  # 0 ~ 4
            url = "https://workey.codeit.kr/ratings/index?year={}&month={}&weekIndex={}".format(year, month, weekIndex)
            response = requests.get(url)
            rating_page = response.text
            soup = BeautifulSoup(rating_page, 'html.parser')

            for tr_tag in soup.select('tr')[1:]:  # 1:인 이유는 헤더 부분만 제외
                td_tags = tr_tag.select('td')
                period = "{}년 {}월 {}주차".format(year, month, weekIndex + 1)  # +1은 0,1,2,3,4인데 실제론 1~4가 필요해서
                row = [
                    period,
                    td_tags[0].get_text(),  # 순위
                    td_tags[1].get_text(),  # 채널
                    td_tags[2].get_text(),  # 프로그램
                    td_tags[3].get_text(),  # 시청률
                ]
                ws.append(row)

wb.save('시청률.xlsx')