from qdrant_client.models import VectorParams, Distance, PointStruct
from core.qdrant import qdrant_client

COLLECTION = "docs"

def init_collection():
    if not qdrant_client.collection_exists(COLLECTION):
        qdrant_client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

def upsert(points):
    qdrant_client.upsert(
        collection_name=COLLECTION,
        points=points
    )

def search(vector):
    return qdrant_client.query_points(
        collection_name=COLLECTION,
        query=vector,
        limit=5,
        with_payload=True
    ).points