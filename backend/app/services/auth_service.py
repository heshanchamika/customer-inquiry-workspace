from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    verify_password,
)
from app.repositories.staff_repo import get_staff_by_email


def authenticate_staff(
    db: Session,
    email: str,
    password: str,
) -> str | None:
    staff = get_staff_by_email(db, email)

    if not staff:
        return None

    if not staff.is_active:
        return None

    if not verify_password(password, staff.hashed_password):
        return None

    return create_access_token(str(staff.id))
