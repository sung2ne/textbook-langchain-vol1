from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3.2")

prompt = ChatPromptTemplate.from_template("""
다음 문서를 3문장으로 요약해주세요.

{document}

요약:
""")

chain = prompt | llm

document_text = text  # 앞의 RecursiveCharacterTextSplitter 예제에서 만든 text
response = chain.invoke({"document": document_text})
print(response.content)
