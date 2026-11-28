from langchain_ollama import ChatOllama
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3.2", format="json")
parser = JsonOutputParser()

template = ChatPromptTemplate.from_messages([
    ("system", "JSON 형식으로 응답하세요."),
    ("human", """{topic}에 대해 알려주세요.
name(이름), description(설명), examples(예시 2개의 목록) 키를 가진 JSON 객체 하나로만 답하세요.""")
])

chain = template | llm | parser

result = chain.invoke({"topic": "Python 리스트"})
print(type(result))  # <class 'dict'>
print(result)
