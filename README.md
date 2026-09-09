# Reminder App

A small reminder application built with FastAPI, SQLAlchemy, PostgreSQL, and a vanilla JavaScript frontend. The app lets you view, create, and delete reminders from a browser interface.

## Features

- Display reminders stored in PostgreSQL
- Create reminders with a title, description, and optional due date
- Delete reminders
- Browser-based interface served by FastAPI

## Technology Stack

- Python 3.11+
- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL
- Pydantic
- Jinja2
- HTML, CSS, and JavaScript

## Requirements

Before starting the application, install:

- Python 3.11 or newer
- PostgreSQL running locally
- A PostgreSQL database named `FastApi`
- PostgreSQL credentials with permission to connect to that database

The application currently expects PostgreSQL on `localhost:5432`. Its connection string is defined in `database.py`.

## Local Setup

### 1. Clone or open the project

Open a terminal in the project directory, the folder containing `main.py`.

### 2. Create a virtual environment

```powershell
python -m venv venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

### 4. Install dependencies

```powershell
python -m pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic jinja2
```

If a dependency file is added later, this can be replaced with:

```powershell
python -m pip install -r requirements.txt
```

### 5. Create the PostgreSQL database

Using `psql` or pgAdmin, create a database named `FastApi`:

```sql
CREATE DATABASE "FastApi";
```

Make sure the PostgreSQL user and password match the connection string in `database.py`, or update that connection string for your local environment.

### 6. Start the application

```powershell
python -m uvicorn main:app --reload
```

The application should be available at:

- http://127.0.0.1:8000
- Interactive API documentation: http://127.0.0.1:8000/docs

Stop the development server with `Ctrl+C`.

## Project Structure

```text
.
├── main.py              # FastAPI application and routes
├── database.py          # SQLAlchemy engine and database session setup
├── models.py            # SQLAlchemy database models
├── schema.py            # Pydantic request schemas
├── crud.py              # Reserved for CRUD helpers
├── templates/
│   └── index.html       # Main web page
└── static/
    ├── app.js           # Frontend behavior and API calls
    └── style.css        # Frontend styling
```

## API Routes

| Method | Route | Purpose |
| --- | --- | --- |
| `GET` | `/` | Serves the reminder web page |
| `GET` | `/reminders` | Returns all reminders |
| `POST` | `/reminders` | Creates a reminder |
| `GET` | `/reminder?Id=<id>` | Returns one reminder |
| `PATCH` | `/edit?Id=<id>` | Updates a reminder |
| `DELETE` | `/reminderD?Id=<id>` | Deletes a reminder |

Example request body for `POST /reminders`:

```json
{
  "title": "Finish project README",
  "description": "Document local setup and database requirements",
  "due_date": "2026-09-30"
}
```

## Important Notes

This project currently depends on a local PostgreSQL server. That does not prevent having a README; the database setup is simply part of the documented prerequisites.

The current source also contains environment-specific configuration that should be updated before sharing or deploying the project:

- `database.py` contains a hardcoded PostgreSQL connection string. Do not commit real passwords. Prefer an environment variable such as `DATABASE_URL`.
- `main.py` contains absolute Windows paths for the `static` and `templates` directories. These paths will not work if the project is moved to another computer.
- The `Reminder` model requires `user_id`, but the create route does not currently assign one. Creating a reminder may therefore fail until user handling is implemented or the field is made optional.
- The application creates database tables automatically on startup with SQLAlchemy. A migration tool such as Alembic would be a better choice as the schema evolves.

## Troubleshooting

### Cannot connect to PostgreSQL

Check that the PostgreSQL service is running, that port `5432` is available, and that the database name and credentials in `database.py` are correct.

### `ModuleNotFoundError`

Activate the virtual environment and install the dependencies again:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic jinja2
```

### Static files or templates cannot be found

The current application uses absolute paths in `main.py`. Update those paths to match your machine, or replace them with paths built relative to the project directory.
