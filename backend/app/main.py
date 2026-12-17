from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.routes.v1.router import api_router

app = FastAPI(
    title="Customer Inquiry Workspace Server",
    description="Customer Inquiry Workspace API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Authorization"],
)

app.include_router(api_router, prefix="/api/v1")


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
