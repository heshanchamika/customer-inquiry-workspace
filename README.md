# Customer Inquiry Workspace

A full-stack customer inquiry management application built to learn python.

## Technology Stack

### Backend

- Python
- FastAPI
- Pydantic
- PostgreSQL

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

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the development server

```bash
python -m uvicorn app.main:app --reload
```

### 6. Access the application

- API: http://localhost:8000
- Health Check: http://localhost:8000/health
- Swagger Documentation: http://localhost:8000/docs
