
from langchain_google_genai import ChatGoogleGenerativeAI

from backend.config import LLM_MODEL


def get_answer(vector_store, question):

    # Retrieve relevant PDF chunks
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    relevant_docs = retriever.invoke(question)

    # Prepare context
    context = "\n\n".join(
        doc.page_content
        for doc in relevant_docs
    )

    # Create prompt
    prompt = f"""
You are a helpful PDF question-answering assistant.

Instructions:
1. Answer using the provided PDF context.
2. Do not invent information.
3. If the answer is not available in the context,
   say that it is not available in the uploaded PDF.
4. Give clear and simple answers.

PDF Context:
{context}

Question:
{question}

Answer:
"""

    # Gemini LLM
    llm = ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        temperature=0
    )

    response = llm.invoke(prompt)

    # Get source page numbers
    sources = sorted({
        doc.metadata.get("page", "Unknown")
        for doc in relevant_docs
    })

    return response.text, sources
