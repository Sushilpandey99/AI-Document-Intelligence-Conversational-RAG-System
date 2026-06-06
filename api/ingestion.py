from fastapi import APIRouter,UploadFile
from services.parser import extract_text
from fastapi import APIRouter, UploadFile
from qdrant_client.models import PointStruct
import uuid

from services.parser import extract_text
from services.chunk import fixed_chunk
from services.embeddings import get_embedding
from services.vector_store import upsert


router = APIRouter()
# @router.get('/')
# def home():
#     return "ingestion"

@router.post("/upload")
async def upload(file:UploadFile , strategy:str = "fixed"):
    text = extract_text(file.file,file.filename)
    chunks = fixed_chunk(text)
    points = []
    for c in chunks:
        vector = get_embedding(c)

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={"text": c}
            )
        )

    upsert(points)

    return {"chunks": len(chunks)}


