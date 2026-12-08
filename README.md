# Corridor — Library Tracker & Backend Practice

A Python backend project built around a **Library Tracker** web application (`proj/lib/`) backed by SQLite, originally created with Flask and migrated to FastAPI + Pydantic + Jinja2, alongside practice modules covering FastAPI, Pydantic, SQL, and Flask basics.

## Project Structure

```text
Corridor/
├── proj/
│   └── lib/
│       ├── api.py              # FastAPI backend (HTML templates + JSON endpoints)
│       ├── app.py              # Original Flask backend
│       ├── db.py               # SQLite schema setup & seed script
│       ├── book.db             # Populated SQLite database
│       ├── static/
│       │   └── style.css
│       └── templates/
│           ├── index.html      # Book list, search, add, and delete UI
│           └── authors.html    # Authors and their books view
├── fastapi/                    # FastAPI practice scripts (routing, request bodies, errors)
├── pydantic/                   # Pydantic v2 models, nested models, validators, serialization
├── sql/                        # SQL join practice queries
├── learn/                      # Early Flask / CLI / Jinja2 exercises
├── requirements.txt
└── JD.txt
```

## Tech Stack

- **Framework:** FastAPI (migrated from Flask)
- **ASGI Server:** Uvicorn
- **Templates:** Jinja2
- **Validation:** Pydantic v2 (`BaseModel`, `Field`, `StrEnum`)
- **Database:** SQLite (`sqlite3`)

## Setup & Running the App

1. **Create and activate a virtual environment** (if not already active):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   pip install python-multipart
   ```
   *(Note: `python-multipart` is required by FastAPI for HTML form submissions in `/add`.)*

3. **(Optional) Initialize/re-seed the database** from `proj/lib`:
   ```powershell
   cd proj/lib
   python db.py
   ```

4. **Run the FastAPI server** from `proj/lib`:
   ```powershell
   cd proj/lib
   python -m uvicorn api:app --reload
   ```

5. **Open in browser:**
   - Library UI: `http://127.0.0.1:8000/`
   - Authors page: `http://127.0.0.1:8000/authors`
   - Interactive API docs (Swagger UI): `http://127.0.0.1:8000/docs`

*(To run the legacy Flask version instead: `python app.py` inside `proj/lib`.)*

## API & Routes (`proj/lib/api.py`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Renders `index.html` with all books in `library` |
| `GET` | `/authors` | Renders `authors.html` listing authors and their books (`LEFT JOIN`) |
| `GET` | `/search?find=...` | Searches books by title (`LIKE`) and renders matches |
| `POST` | `/add` | Adds a book (`title`, `status`, `rating`) from form data and redirects (`303`) to `/` |
| `POST` | `/delete/{book_id}` | Deletes a book by `rowid` and redirects (`303`) to `/` |
| `GET` | `/books` | Returns all rows from `library` as JSON |
| `GET` | `/health` | Health-check JSON endpoint |
