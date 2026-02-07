from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from engine import llm  # Imports our Groq logic

app = FastAPI()

# Enable CORS (Allows the frontend to talk to this backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the data format coming from the frontend
class QuestionRequest(BaseModel):
    question: str
    use_llm: bool = True

@app.get("/")
def health_check():
    return {"status": "online", "system": "Edge AI Cluster Active"}

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    try:
        # We don't use context chunks anymore since we aren't doing RAG
        # We just pass the raw question to the Groq Engine
        answer = llm.generate_answer(request.question, context_chunks=[])
        return {"answer": answer}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Listen on all interfaces so ADB can tunnel to it
    uvicorn.run(app, host="0.0.0.0", port=8000)