from fastapi import APIRouter

from app.api.v1.endpoints.auth_routes import router as auth_router
from app.api.v1.endpoints.inquiry_routes import router as inquiry_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(inquiry_router)