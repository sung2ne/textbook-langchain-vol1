import os

# Streamlit Secrets 또는 환경 변수
MODEL_NAME = os.getenv("LLM_MODEL", "llama3.2")
DATA_FILE = os.getenv("DATA_FILE", "products.json")
