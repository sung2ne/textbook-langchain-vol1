from operator import itemgetter
from langchain_core.runnables import RunnableLambda

chain = itemgetter("name") | RunnableLambda(lambda x: f"Hello, {x}!")
result = chain.invoke({"name": "Alice", "age": 30})
print(result)  # Hello, Alice!
