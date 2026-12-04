# 📚 PDF RAG Chatbot

An AI-powered PDF Question Answering Chatbot built using **Retrieval-Augmented Generation (RAG)**. Users can upload PDF documents and ask multiple questions based on the content of the uploaded PDF.

The chatbot retrieves relevant information from the PDF and generates answers using Google's Gemini LLM.

## 🚀 Features

- Upload and process PDF documents.
- Extract text from PDF files.
- Split text into smaller chunks.
- Generate embeddings using Google Gemini Embeddings.
- Store and retrieve document embeddings using ChromaDB.
- Ask multiple questions about the uploaded PDF.
- Generate context-based answers using Gemini.
- Display source page numbers.
- Handle invalid files and empty questions.
- FastAPI backend and Streamlit frontend.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Frontend UI |
| FastAPI | Backend API |
| LangChain | RAG Pipeline |
| Google Gemini | LLM |
| Gemini Embeddings | Text Embeddings |
| ChromaDB | Vector Database |
| PyPDF | PDF Text Extraction |
| uv | Python Package Manager |

## 🏗️ Project Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
FastAPI Backend
  |
  v
PDF Text Extraction
  |
  v
Text Chunking
  |
  v
Gemini Embeddings
  |
  v
ChromaDB Vector Store
  |
  v
Similarity Search
  |
  v
Relevant Context + User Question
  |
  v
Gemini LLM
  |
  v
Generated Answer
```

## 📁 Project Structure

```text
rag-chatbot/
│
├── frontend/
│   └── app.py
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── pdf_loader.py
│   ├── vector_store.py
│   └── rag_chain.py
│
├── data/
│   └── chroma_db/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-chatbot.git
cd pdf-rag-chatbot
```

### 2. Install Dependencies

Install `uv` if it is not already installed.

```bash
pip install uv
```

Install project dependencies:

```bash
uv pip install -r requirements.txt
```

### 3. Configure Google API Key

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or API key to GitHub.

## ▶️ How to Run

### Start the FastAPI Backend

Open the first terminal:

```bash
uv run uvicorn backend.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Streamlit Frontend

Open a second terminal:

```bash
uv run streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

## 💡 How It Works

1. User uploads a PDF document.
2. PyPDF extracts text from the document.
3. LangChain splits the extracted text into smaller chunks.
4. Gemini Embeddings converts text chunks into vectors.
5. ChromaDB stores the generated embeddings.
6. When the user asks a question, relevant chunks are retrieved using similarity search.
7. Retrieved context is passed to the Gemini LLM.
8. Gemini generates an answer based on the retrieved PDF content.

## 🧪 Testing

The application was tested for:

- Successful PDF upload and processing.
- Multiple questions on the uploaded PDF.
- Questions whose answers are not available in the PDF.
- Empty question validation.
- Invalid file upload validation.
- Backend connection error handling.
- Backend restart behaviour.

## 🔮 Future Improvements

- Chat history and conversation management.
- Support for multiple PDF documents.
- Persistent document storage.
- Improved user interface.
- Deployment using cloud platforms.
- Authentication and user management.

## 👨‍💻 Author

GOWTHAM R

AI Engineering Learner

## ⭐ Acknowledgement

Built as a learning project to understand Retrieval-Augmented Generation (RAG), vector databases, embeddings, LLM integration, and API-based application development.
