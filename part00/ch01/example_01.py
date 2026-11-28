# LangChain 없이 OpenAI API 직접 호출
import os
import openai

model = os.getenv("OPENAI_MODEL", "gpt-6-luna")
response = openai.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "안녕하세요"}]
)
print(response.choices[0].message.content)

# LangChain으로 같은 작업
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model=model)
print(llm.invoke("안녕하세요").content)
