from bs4 import BeautifulSoup
import requests

response = requests.get('https://n.news.naver.com/article/020/0003689002?type=main')

if response.status_code == 200:
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    title = soup.select_one('#title_area > span').get_text()
    print(title)

