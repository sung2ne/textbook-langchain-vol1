# Ollama 사용
from langchain_ollama import ChatOllama
llm = ChatOllama(model="llama3.2")

# OpenAI로 변경
import os
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-6-luna"))
