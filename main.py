import google.generativeai as genai     #ai 호출하는 함수
import os
from dotenv import load_dotenv
import requests

def send_discord(webhook_url, message):
    """
    디스코드 웹훅으로 메시지를 쏘는 함수
    """

    data = {"content": message}
    try:
        requests.post(webhook_url, json=data)
    except Exception as e:
        print(f"디스코드 전송 실패 : {e}")

# 1. 함수 호출

from scraper import scrape_article      #URL 가져오는 함수
from crawler import get_top_stories     #가져온 URL로 내용 읽어오는 함수


# 2. 환경변수 & AI 설정

load_dotenv()
API_key = os.getenv("GEMINI_API_KEY")
URL = os.getenv("DISCORD_WEBHOOK_URL")
genai.configure(api_key=API_key)
model = genai.GenerativeModel("gemini-2.5-flash")

def summarize(text):
    """
    AI에게 뉴스 본문을 주고 3줄 요약을 부탁하는 함수
    """

    prompt = f"다음 IT 기술 뉴스를 한국어로 3줄 요약해줘:\n\n{text}"

    response = model.generate_content(prompt)
    return response.text

def main():
    print("데일리 테크 뉴스 봇이 동작합니다.")

    # 크롤러 동작
    print("뉴스 목록을 수집합니다.")
    news_list = get_top_stories()

    for news in news_list:
        news_title = news["title"]
        news_url = news["url"]

        print(f"\n분석 시작 : {news_title}")

        #스크래퍼 동작
        content = scrape_article(news_url)

        if len(content) < 50 :
            print("본문 내용 추출 실패. 다음 기사로 넘어갑니다.")
            continue

        #AI 요약 실행

        try:
            print("AI가 기사를 읽고 요약 중입니다.")
            summary = summarize(content)

            #결과 출력
            print(f"--[AI 요약 결과] --\n{summary}\n------------------------------------")

            #디스코드로 전송
            final_message = f"{news_title}\n\n{news_url}\n\n{summary}"
            send_discord(URL, final_message)
        except Exception as e:
            print(f"AI 요약 중 에러: {e}")



if __name__ == "__main__":
    main()
