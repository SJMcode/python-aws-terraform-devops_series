import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    conn= psycopg2.connect(
        host = os.getenv("DB_HOST"),
        port = os.getenv("PORT"),
        user =  os.getenv("USER"),
        database = os.getenv("DB_NAME"),
        password = os.getenv("PASSWORD")
    )
    return conn