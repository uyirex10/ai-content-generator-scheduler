import psycopg2
from app.core.config import Config


def get_connection():
    return psycopg2.connect(Config.DATABASE_URL)