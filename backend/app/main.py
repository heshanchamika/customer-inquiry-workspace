from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db

from app.api.v1.endpoints.auth import router as auth_router

app = FastAPI(
    title="Customer Inquiry Workspace Server",
    description="Customer Inquiry Workspace API",
    version="1.0.0",
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "success": True,
        "message": "Welcome to Customer Inquiry Workspace Server",
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "message": "Customer Inquiry Workspace Server is Running !",
    }


@app.get("/health/database")
def database_health_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "success": True,
        "message": "Database connection is healthy",
    }
