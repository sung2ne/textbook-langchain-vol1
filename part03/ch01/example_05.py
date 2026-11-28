import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()  # .env 파일의 OPENAI_API_KEY(넣어 두었다면 OPENAI_MODEL도)를 읽습니다

llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-6-luna"))
response = llm.invoke("안녕하세요!")
print(response.content)
