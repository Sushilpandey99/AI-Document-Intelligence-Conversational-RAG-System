from qdrant_client import QdrantClient
import os 
from dotenv import load_dotenv

qdrant_client = QdrantClient(
    host= os.getenv("QDRANT_HOST"),
    port= os.getenv("QDRANT_PORT")
)