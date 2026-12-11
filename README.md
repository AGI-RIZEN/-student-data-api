# Student Data API & Analytics Feed

Two small services sharing one SQLite database: a FastAPI service that
manages student records, and a Flask microservice that serves aggregated
analytics from the same data.

**Tech stack:** Python, FastAPI, Flask, SQLAlchemy, SQLite

## What it does

- **Student Data API** (`app/main.py`) — a FastAPI service for managing
  students, grades, and attendance, with Pydantic request/response
  validation (`app/schemas.py`) and SQLAlchemy ORM models
  (`app/models.py`).
  - `POST /students`, `GET /students`, `GET /students/{id}`, `DELETE /students/{id}`
  - `POST /students/{id}/grades`, `GET /students/{id}/grades`
  - `POST /students/{id}/attendance`, `GET /students/{id}/attendance`
- **Analytics feed** (`analytics_service/app.py`) — a Flask microservice
  that reads the same SQLite database and serves aggregated JSON for an
  internal analytics dashboard:
  - `GET /analytics/summary` — student count, average score, attendance rate
  - `GET /analytics/students/{id}` — per-student averages by subject + attendance rate
  - `GET /analytics/leaderboard` — students ranked by average score

## Project structure

```
student-data-api/
├── app/
│   ├── database.py        # SQLAlchemy engine/session (SQLite)
│   ├── models.py          # Student, Grade, Attendance ORM models
│   ├── schemas.py         # Pydantic request/response schemas
│   ├── crud.py             # database operations
│   ├── main.py              # FastAPI app and routes
│   └── seed.py              # seeds sample students/grades/attendance
├── analytics_service/
│   └── app.py              # Flask analytics microservice
└── data/                   # SQLite database file (gitignored, created by seed.py)
```

## Running it

```bash
pip install -r requirements.txt
python -m app.seed                 # creates and seeds data/students.db

# terminal 1
uvicorn app.main:app --reload --port 8000

# terminal 2
flask --app analytics_service.app run --port 5001
```

Example:

```bash
curl http://127.0.0.1:8000/students
curl http://127.0.0.1:5001/analytics/leaderboard
```
