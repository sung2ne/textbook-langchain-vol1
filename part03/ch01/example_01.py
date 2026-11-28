from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")
response = llm.invoke("안녕하세요!")

print(type(response))
print(response)
