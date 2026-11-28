llm = ChatOllama(
    model="llama3.2",
    temperature=0.7,     # 낮을수록 일관되고 높을수록 다양함 (Ollama 기본값 0.8)
    num_predict=100,     # 최대 생성 토큰 수
)
