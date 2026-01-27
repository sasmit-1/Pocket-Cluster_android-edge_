from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader

from engine.embedding import (
    chunk_text,
    build_faiss_index,
    search,
)

from engine.llm import generate_answer

app = FastAPI()

vector_index = None
text_chunks = []

@app.get("/")
def health():
    return {"status": "Backend running"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_index, text_chunks

    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    reader = PdfReader(file.file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    text_chunks = chunk_text(text)
    vector_index, _ = build_faiss_index(text_chunks)

    return {
        "filename": file.filename,
        "chunks_created": len(text_chunks),
    }

@app.post("/ask")
async def ask_question(question: str):
    if vector_index is None:
        return {"error": "No document uploaded yet"}

    context_chunks = search(question, vector_index, text_chunks)

    try:
        answer = generate_answer(question, context_chunks)
    except Exception as e:
        return {
            "question": question,
            "retrieved_context": context_chunks[:2],
            "llm_error": "LLM unavailable",
            "details": str(e),
        }

    return {
        "question": question,
        "answer": answer,
    }