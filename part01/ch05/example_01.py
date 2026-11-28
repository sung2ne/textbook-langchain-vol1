from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"키 설정됨: {api_key[:10]}..." if api_key else ".env에서 OPENAI_API_KEY를 찾지 못했습니다.")
