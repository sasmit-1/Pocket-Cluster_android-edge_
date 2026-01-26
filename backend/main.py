from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader

from engine.embedding import (
    chunk_text,
    build_faiss_index,
    search,
)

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

    results = search(question, vector_index, text_chunks)

    return {
        "question": question,
        "matched_chunks": results,
    }