import sqlite3
from pathlib import Path
from enum import StrEnum
from pydantic import BaseModel, Field 
from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "book.db"

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")
# use this object for html files and other content

class Status(StrEnum):
    done = "done"
    reading = "reading"
    wishlist = "wishlist"

class Book(BaseModel):
    title: str
    status: Status
    rating: int = Field(ge=1, le=5)
    author_id: int | None = None

class Authors(BaseModel):
    author_id: int
    name: str

def get_db_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/health")
async def health():
    return {"message": "Backend is up and running !!"}

@app.get("/")
def root(request: Request):
    conn = get_db_connection()
    try:
        books = conn.execute("SELECT rowid, title, status, rating FROM library").fetchall()
    finally:
        conn.close()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"books": books},
    )

@app.get("/authors")
def get_authors(request: Request):
    conn = get_db_connection()
    try:
        table = conn.execute(
            """
            SELECT
                authors.name,
                library.title
            FROM
                authors
                LEFT JOIN library ON authors.author_id == library.author_id
            ORDER BY
                authors.name, library.title
            """
        ).fetchall()
    finally:
        conn.close()

    auths: dict[str, list[str]] = {}
    for row in table:
        name = row["name"]
        title = row["title"]
        if name not in auths:
            auths[name] = []
        if title:
            auths[name].append(title)

    return templates.TemplateResponse(
        request=request,
        name="authors.html",
        context={"auths": auths},
    )

@app.get("/search")
def find_book(request: Request, find: str = ""):
    query = find.strip()
    if not query:
        return RedirectResponse(url="/", status_code=303)
    conn = get_db_connection()
    try:
        books = conn.execute("SELECT rowid, title, status, rating FROM library").fetchall()
        similar = conn.execute(
            "SELECT rowid, title, status, rating FROM library WHERE title LIKE ?",
            (f"%{query}%",),
        ).fetchall()
    finally:
        conn.close()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"similar": similar, "books": books},
    )

@app.post("/add")
def add_book(
    title: str = Form(...),
    status: Status = Form(...),
    rating: int = Form(...),
):
    clean_title = title.strip()
    if clean_title:
        conn = get_db_connection()
        try:
            conn.execute(
                "INSERT OR IGNORE INTO library(title, status, rating) VALUES (?,?,?)",
                (clean_title, status.value, rating),
            )
            conn.commit()
        finally:
            conn.close()
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{book_id}")
def delete_book(book_id: int):
    conn = get_db_connection()
    try:
        conn.execute("DELETE FROM library WHERE rowid = ?", (book_id,))
        conn.commit()
    finally:
        conn.close()
    return RedirectResponse(url="/", status_code=303)

@app.get("/books")
def get_books():
    conn = get_db_connection()
    try:
        rows = conn.execute("SELECT * FROM library").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
