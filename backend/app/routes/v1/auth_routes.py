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
    response_model=StaffResponse,
    status_code=status.HTTP_200_OK,
)
def login(
    credentials: StaffLogin,
    response: Response,
    db: Session = Depends(get_db),
):
    result = authenticate_staff(
        db=db,
        email=credentials.email,
        password=credentials.password,
    )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    staff, access_token = result
    
    response.headers["Authorization"] = access_token
    
    return staff


@router.get(
    "/me",
    response_model=StaffResponse,
)
def get_current_staff_endpoint(
    current_staff: Staff = Depends(get_current_staff),
):
    return current_staff
