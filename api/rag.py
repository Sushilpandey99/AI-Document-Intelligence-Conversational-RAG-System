from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.embeddings import get_embedding
from services.vector_store import search
from services.llm import generate
from services.memory import save, load

router = APIRouter()

class Query(BaseModel):
    session_id: str
    query: str

@router.get("/")
def rag_home():
    return {"message": "RAG API - Use /chat endpoint with POST"}

@router.post("/chat")
def chat(data: Query):
    try:
        history = load(data.session_id)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Redis connection failed: {str(e)}")

    try:
        query_vector = get_embedding(data.query)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Embedding service failed: {str(e)}")

    try:
        results = search(query_vector)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Qdrant vector search failed. Is Qdrant running? Error: {str(e)}")

    context = "\n".join([r.payload["text"] for r in results]) if results else "No documents found"

    prompt = f"""
History:
{history}

Context:
{context}

User:
{data.query}

Answer clearly.
"""

    try:
        answer = generate(prompt)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"LLM generation failed. Is Ollama running? Error: {str(e)}")

    try:
        save(data.session_id, "user", data.query)
        save(data.session_id, "assistant", answer)
    except Exception as e:
        # Log but don't fail - still return the answer even if save fails
        print(f"Warning: Failed to save chat history: {e}")

    return {"answer": answer}