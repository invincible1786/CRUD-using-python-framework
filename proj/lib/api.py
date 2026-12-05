import sqlite3
from pathlib import Path
from enum import StrEnum
from pydantic import BaseModel  
from fastapi import FastAPI

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "book.db"

class Status(StrEnum):
    done = "done"
    reading = "reading"
    wishlist = "wishlist"

class Book(BaseModel):
    title: str
    status: 
    rating:
    author_id:

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
async def root():
    return {"message": "Backend is up and running !!"}

@app.get("/books")
def get_books():
    conn = get_db_connection()
    try:
        rows = conn.execute("SELECT * FROM library").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
