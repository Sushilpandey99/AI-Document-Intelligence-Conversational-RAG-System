import redis 
import os
from dotenv import load_dotenv

load_dotenv()
REDIS_HOST = host = os.getenv("REDIS_HOST"),
REDIS_PORT = os.getenv("REDIS_PORT"),
print(REDIS_HOST)
print(REDIS_PORT)
redis_client = redis.Redis(
    host = os.getenv("REDIS_HOST"),
    port = os.getenv("REDIS_PORT"),
    decode_responses= True
)
try: 
    if redis_client.ping():
        print("Reis is connected sucessfully")
except redis.RedisError  as e:
    print("Redis error occured")