from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(3) # 웹사이트 페이지 로딩이 완료되기까지 몇초를 기다리겠다

driver.get('https://workey.codeit.kr/music')
sleep(3) # 에러가 발생할 수 있는 웹페이지가 코드가 로드되거나 바뀌는 부분 뒤의 부분

driver.execute_script('window.scrollTo(0, 200);')
scroll_height = driver.execute_script('return document.body.scrollHeight')
print(scroll_height)

#popular_artists = []

#for element in driver.find_elements(by=By.CSS_SELECTOR, value='ul.popular__order li'):
#    popular_artists.append(element.text.strip())

#print(popular_artists)

sleep(5)
driver.quit()
