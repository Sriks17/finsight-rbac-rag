from .rag_module import get_rag_chain


async def ask_rag(question: str, role: str, cohere_api_key: str = None) -> dict:
    chain = get_rag_chain(user_role=role, cohere_api_key=cohere_api_key)
    result = chain.invoke({"input": question})
    # Result is now a string from the StrOutputParser
    return {"answer": result if isinstance(result, str) else str(result)}

    """
      # result now includes: {"context": [...], "answer": "..."}
    return {
        "answer": result["answer"],
        "context": result["context"]
    }"""