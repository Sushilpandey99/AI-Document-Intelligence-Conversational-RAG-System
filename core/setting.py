from dotenv import load_dotenv
import os
load_dotenv()
DB_USER = os.getenv("DB_user")
DB_PASSWORD = os.getenv("DB_password")
DB_HOST = os.getenv("DB_host")
DB_PORT = os.getenv("DB_port")
DB_NAME = os.getenv("DB_name")
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

REDIS_HOST = os.getenv("localhost")
