from langchain_core.runnables import RunnableLambda

# 체인 안에서 자동으로 RunnableParallel로 변환된다
parallel = {
    "upper": RunnableLambda(lambda x: x.upper()),
    "lower": RunnableLambda(lambda x: x.lower()),
}
