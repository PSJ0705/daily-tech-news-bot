# \# Daily Tech News AI Bot

# 

# !\[Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python\&logoColor=white)

# !\[Gemini](https://img.shields.io/badge/AI-Google%20Gemini-orange?logo=google\&logoColor=white)

# !\[Discord](https://img.shields.io/badge/Notification-Discord-5865F2?logo=discord\&logoColor=white)

# 

# \[Hacker News]의 인기 기술 기사를 자동으로 수집하고, \[google Gemini AI]를 활용해 한국어로 핵심만 요약한 뒤 \[Discord]로 알림을 보내주는 자동화 봇입니다.

# 

# ---

# 

# \##실행 결과

# 

<img width="1834" height="896" alt="image" src="https://github.com/user-attachments/assets/b70a48e6-ef7e-4ee3-87c0-0eba7d7d62fe" />



# 

# ---

# 

# \##주요 기능

# 

# 1\.  자동 수집 (Crawler): Hacker News API를 연동하여 실시간 상위 인기 뉴스 URL을 수집합니다.

# 2\.  본문 추출 (Scraper): `BeautifulSoup`를 사용하여 웹페이지의 광고나 잡다한 태그를 제거하고 순수 본문 텍스트만 추출합니다.

# 3\.  AI 요약 (Summarizer): 추출된 본문을 Google Gemini 2.5 Flash 모델에게 전달하여, 한국어로 3줄 요약합니다.

# 4\.  알림 전송 (Notifier): 요약된 내용과 원문 링크를 Discord Webhook을 통해 개인 채널로 즉시 전송합니다.

# 

# ---

# 

# \## 기술 스택 (Tech Stack)

# 

# \* Language: Python 3.x

# \* Libraries:

# &nbsp;   - `requests` (API 호출 및 웹 요청)

# &nbsp;   - `beautifulsoup4` (HTML 파싱 및 데이터 정제)

# &nbsp;   - `google-generativeai` (LLM 모델 연동)

# &nbsp;   - `python-dotenv` (환경 변수 관리)

# \* Infrastructure: Discord Webhook

# 

# ---

# 

# \## 설치 및 실행 방법 (How to Run)

# 

# 1\. 프로젝트 클론

# ```bash

# git clone \[https://github.com/본인아이디/daily-tech-news-bot.git](https://github.com/본인아이디/daily-tech-news-bot.git)

# cd daily-tech-news-bot

