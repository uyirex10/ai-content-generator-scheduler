import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DATABASE_URL = os.getenv("DATABASE_URL")
    AI_MODEL = os.getenv("AI_MODEL", "phi")