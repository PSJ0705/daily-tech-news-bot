# \# Daily Tech News AI Bot



# \[Hacker News]의 인기 기술 기사를 자동으로 수집하고, \[google Gemini AI]를 활용해 한국어로 핵심만 요약한 뒤 \[Discord]로 알림을 보내주는 자동화 봇입니다.



# ---

# 

# \##실행 결과



<img width="1834" height="896" alt="image" src="https://github.com/user-attachments/assets/b70a48e6-ef7e-4ee3-87c0-0eba7d7d62fe" />



# ---



# \##주요 기능


# 1\.  자동 수집 (Crawler): Hacker News API를 연동하여 실시간 상위 인기 뉴스 URL을 수집합니다.

# 2\.  본문 추출 (Scraper): `BeautifulSoup`를 사용하여 웹페이지의 광고나 잡다한 태그를 제거하고 순수 본문 텍스트만 추출합니다.

# 3\.  AI 요약 (Summarizer): 추출된 본문을 Google Gemini 2.5 Flash 모델에게 전달하여, 한국어로 3줄 요약합니다.

# 4\.  알림 전송 (Notifier): 요약된 내용과 원문 링크를 Discord Webhook을 통해 개인 채널로 즉시 전송합니다.




# \## 기술 스택 (Tech Stack)



# \* Language: Python 3.x

# \* Libraries:

# &nbsp;   - `requests` (API 호출 및 웹 요청)

# &nbsp;   - `beautifulsoup4` (HTML 파싱 및 데이터 정제)

# &nbsp;   - `google-generativeai` (LLM 모델 연동)

# &nbsp;   - `python-dotenv` (환경 변수 관리)

# \* Infrastructure: Discord Webhook


# ---



# \## 설치 및 실행 방법 (How to Run)


# 1\. 프로젝트 클론


# git clone \[https://github.com/본인아이디/daily-tech-news-bot.git](https://github.com/본인아이디/daily-tech-news-bot.git)

# cd daily-tech-news-bot


# 가상환경 생성 (권장)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 라이브러리 설치
pip install -r requirements.txt

GEMINI_API_KEY=여기에_구글_API키_입력
DISCORD_WEBHOOK_URL=여기에_디스코드_웹훅_URL_입력

# 실행
python main.py

