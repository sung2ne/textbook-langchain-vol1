# 방법 1: 전역 설정 (모든 체인)
from langchain_core.globals import set_debug
set_debug(True)

# 방법 2: 특정 체인 호출만
from langchain_core.tracers import ConsoleCallbackHandler

chain = prompt | llm | parser  # PART 04 Ch 01 「첫 번째 체인」의 prompt, llm, parser
chain.invoke(
    {"question": "LangChain이 뭐야?"},
    config={"callbacks": [ConsoleCallbackHandler()]}
)
