from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    verify_password,
)
from app.models.staff import Staff
from app.repositories.staff_repo import get_staff_by_email


def authenticate_staff(
    db: Session,
    email: str,
    password: str,
) -> tuple[Staff, str] | None:

    staff = get_staff_by_email(db, email.strip().lower())

    # check user exists
    if not staff:
        return None

    # check user is active
    if not staff.is_active:
        return None

    if not verify_password(password, staff.hashed_password):
        return None
    
    access_token = create_access_token(str(staff.id))

    return staff, access_token
