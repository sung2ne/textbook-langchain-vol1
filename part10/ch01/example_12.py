# chain = {document}·{question} 자리를 가진 프롬프트 | llm | parser (PART 07 Ch 02)
def qa(question, documents):
    context = "\n\n".join(doc.page_content for doc in documents)
    return chain.invoke({"document": context, "question": question})
