import os
from dotenv import load_dotenv
import google.generativeai as genai

#AI에게 텍스트를 주면 요약해주는 역할

load_dotenv()

API_key = os.getenv("GEMINI_API_KEY")
URL = os.getenv("DISCORD_WEBHOOK_URL")

genai.configure(api_key=API_key)

model = genai.GenerativeModel("gemini-2.5-flash")

print("AI에게 테스트하는 중")
response = model.generate_content("안녕, 테스트 중이야.")

print(f"답변: {response.text}")