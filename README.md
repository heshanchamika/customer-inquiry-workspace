# Customer Inquiry Workspace

A full-stack customer inquiry management application built to learn python.

## Technology Stack

### Backend

- Python
- FastAPI
- Pydantic
- PostgreSQL
- Alembic – Database migrations
- PyJWT – JWT authentication
- pwdlib with Argon2 – Password hashing

### Frontend

- Next.js
- TypeScript

## Backend Setup

### Prerequisites

- Python 3.14
- pip

### 1. Navigate to the backend

```bash
cd backend
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

or
```bash
pip install -r requirements.txt
```

### 5. Create and update .env file DATABASE_URL (Use .env.example)

### 6. Configure PostgreSQL

Create the project database:
```bash
CREATE DATABASE coffee_ninja_db;
```

### 7. Run database migrations
```bash
alembic upgrade head
```

### 8. Seed staff accounts

```bash
python -m scripts.seed_staff
```

### 9. Start the development server

```bash
python -m uvicorn app.main:app --reload
```

### 10. Run tests

- Inquiry Status Test
```bash
pytest tests/unit/test_inquiry_status.py -v
```

### 6. Access the application

- API: http://localhost:8000
- Health Check: http://localhost:8000/health
- Swagger Documentation: http://localhost:8000/docs
