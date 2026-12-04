
import streamlit as st

from pdf_loader import load_pdf
from vector_store import create_vector_store
from rag_chain import get_answer


# Page configuration
st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚",
    layout="centered"
)

st.title("📚 PDF RAG Chatbot")

st.write(
    "Upload a PDF and ask questions about its content."
)


# Initialize vector store
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None


# Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


# Process PDF
if uploaded_file is not None:

    if st.button("Process PDF"):

        with st.spinner("Processing PDF..."):

            try:

                pages = load_pdf(uploaded_file)

                if not pages:

                    st.error(
                        "No readable text found in this PDF."
                    )

                else:

                    vector_store = create_vector_store(pages)

                    st.session_state.vector_store = vector_store

                    st.success(
                        "PDF processed successfully!"
                    )

            except Exception as e:

                st.error(f"Error processing PDF: {e}")


# Question answering section

if st.session_state.vector_store is not None:
    st.divider()
    st.subheader("Chat with your PDF")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display previous questions and answers
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                st.caption(f"Source pages: {message['sources']}")

    # Input appears at the bottom
    question = st.chat_input("Ask another question about your PDF...")

    if question:
        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("Generating answer..."):
            try:
                answer, sources = get_answer(
                    st.session_state.vector_store,
                    question.strip()
                )

                st.session_state.messages.append({
                    "role": "user",
                    "content": question
                })

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": ", ".join(map(str, sources))
                })

                st.rerun()

            except Exception as error:
                st.error(f"Error generating answer: {error}")

