# Ticket Triage API

A backend application built using Python, FastAPI, and PostgreSQL to manage customer support tickets through REST APIs.

## Features

- Create new support tickets
- Retrieve all tickets
- Retrieve a ticket by ID
- Update ticket status
- Filter tickets by status and priority
- Pagination using skip and limit
- Sort tickets by creation date
- Input validation using Pydantic
- PostgreSQL database integration

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn

## Project Structure

```text
ticket-triage-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   └── routes/
│       ├── __init__.py
│       └── tickets.py
│
├── tests/
│   └── test_api.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ommsutar/ticket-triage-api.git
cd ticket-triage-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root directory and add your PostgreSQL credentials.

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ticketflow_db
```

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/health/db` | Check database connection |
| POST | `/tickets/` | Create a ticket |
| GET | `/tickets/` | Get all tickets |
| GET | `/tickets/{ticket_id}` | Get a ticket by ID |
| PATCH | `/tickets/{ticket_id}/status` | Update ticket status |

## API Documentation

After starting the application, visit:

http://127.0.0.1:8000/docs

## Current Development Status

The core ticket management APIs, PostgreSQL integration, request validation, filtering, sorting, pagination, and modular routing are implemented.

More features, including database migrations, automated testing, authentication, and advanced ticket management, are planned for future development.