# 토큰: LLM이 처리하는 텍스트 단위
# 같은 글도 토크나이저마다 토큰 수가 다름

import tiktoken
enc = tiktoken.encoding_for_model("gpt-4o")  # o200k_base
print(len(enc.encode("안녕하세요")))  # 2 (이전 세대 cl100k_base로는 5)
