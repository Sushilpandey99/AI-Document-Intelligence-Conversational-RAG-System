from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from api.test_db import get_db
from api import ingestion,rag, booking
from core.redis import redis_client 
from core.qdrant import qdrant_client
from services.vector_store import init_collection
app = FastAPI()
init_collection()
app.include_router(ingestion.router,prefix="/api/ingestion")
app.include_router(booking.router, prefix="/api/booking")
app.include_router(rag.router, prefix="/api/rag")

# @app.get("/")
# def root():
#     return {"message": "Welcome to the home page!"}


# @app.get("/set")
# def set_value():
#     redis_client.set("name", "sushil")
#     return {"message": "value set"}

# @app.get("/get")
# def get_value():
#     value = redis_client.get("name")
# #     return {"value": value}

# @app.get("/test-db")
# def test_db(database: Session = Depends(get_db)):
#     result = database.execute(text("SELECT 1"))
#     return {"result": result.scalar()} #Converts SQL result into a single value
# @app.get("/qdrant")
# def qdrant_one():
#     try:
#         collections = qdrant_client.get_collections()
#         print("Qdrant connected successfully")
#     except Exception as e:
#         print("Qdrant connection failed:", e)