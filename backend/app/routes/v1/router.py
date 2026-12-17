from fastapi import APIRouter

from app.routes.v1.auth_routes import router as auth_router
from app.routes.v1.inquiry_routes import router as inquiry_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["Auth"])
api_router.include_router(inquiry_router, prefix="/inquiries", tags=["Inquiries"])