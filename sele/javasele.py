from time import sleep
from selenium import webdriver

driver = webdriver.Chrome()
driver.implicitly_wait(3)

driver.get('https://workey.codeit.kr/music')
sleep(3)

driver.execute_script('window.scrollTo(0, 200);')
scroll_height = driver.execute_script('return document.body.scrollHeight')
print(scroll_height)

# 현재 scrollHeight 가져오기
last_height = driver.execute_script('return document.body.scrollHeight')

sleep(3)

while True:
    # scrollHeight까지 스크롤
    driver.execute_script('window.scrollTo(0, document.body.scrollHeight)')

    # 새로운 내용 로딩될 때까지 기다림
    sleep(1)

    # 새로운 내용 로딩됐는지 확인
    new_height = driver.excute_script('return document.body.scrollHeight')
    if new_height == last_height:
        break
    last_height = new_height

sleep(5)


driver.quit()
