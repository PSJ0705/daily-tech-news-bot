from wsgiref import headers

from bs4 import BeautifulSoup
import requests
from pyasn1_modules.rfc2985 import contentType


# URL에서 본문 텍스트 꺼내는 역할

def scrape_article(url):
    headers = {"user-agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')

        content_list = []

        for p in paragraphs:
            text = p.get_text().strip()
            if len(text)> 10:
                content_list.append(text)
        return "\n".join(content_list)

    except Exception as e:
        return f"실패 : {e}"


if __name__ == "__main__":
    # 테스트용
    test_url = "https://techcrunch.com/"
    print(scrape_article(test_url))