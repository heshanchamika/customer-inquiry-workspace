from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.staff import Staff
from app.routes.dependencies.auth import get_current_staff
from app.schemas.auth_schema import StaffLogin
from app.schemas.staff_schema import StaffResponse
from app.services.auth_service import authenticate_staff

router = APIRouter()

@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
)
def login(
    credentials: StaffLogin,
    response: Response,
    db: Session = Depends(get_db),
):
    access_token = authenticate_staff(
        db=db,
        email=credentials.email,
        password=credentials.password,
    )

    if access_token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    response.headers["Access-Token"] = access_token
    
    return {
        "success": True,
        "message": "Login Successful"
    }


@router.get(
    "/me",
    response_model=StaffResponse,
)
def get_current_staff_endpoint(
    current_staff: Staff = Depends(get_current_staff),
):
    return current_staff
