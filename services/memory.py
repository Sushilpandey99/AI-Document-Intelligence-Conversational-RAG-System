import json
from core.redis import redis_client

def save(session_id, role, message):
    redis_client.rpush(
        f"chat:{session_id}",
        json.dumps({"role": role, "message": message})
    )

def load(session_id):
    data = redis_client.lrange(f"chat:{session_id}", 0, -1)
    return [json.loads(i) for i in data]