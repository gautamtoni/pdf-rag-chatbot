
from fastapi import FastAPI, UploadFile, File, HTTPException
from io import BytesIO

from backend.pdf_loader import load_pdf
from backend.vector_store import create_vector_store

from pydantic import BaseModel
from backend.rag_chain import get_answer

app = FastAPI(
    title="PDF RAG Chatbot API",
    description="Backend API for PDF question answering",
    version="1.0.0"
)

# Stores the currently uploaded PDF's vector store
vector_store = None


@app.get("/")
def home():
    return {"message": "PDF RAG Chatbot API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_store

    filename = (file.filename or "").strip()
    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file: {filename}. Please upload a PDF."
        )

    try:
        file_content = await file.read()

        if not file_content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        pages = load_pdf(BytesIO(file_content))

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this PDF."
            )

        vector_store = create_vector_store(pages)

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": file.filename,
            "total_pages": len(pages)
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    if vector_store is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload and process a PDF first."
        )

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        answer, sources = get_answer(
            vector_store,
            question
        )

        return {
            "question": question,
            "answer": answer,
            "source_pages": sources
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

