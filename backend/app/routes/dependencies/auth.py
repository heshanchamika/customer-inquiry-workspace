from uuid import UUID

import jwt
from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db
from app.models.staff import Staff
from app.repositories.staff_repo import get_staff_by_id


def get_current_staff(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> Staff:

    unauthorized_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired authentication token",
    )

    if not authorization:
        raise unauthorized_exception

    try:
        access_token = authorization.strip()
        
        payload = jwt.decode(
            access_token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
        )

        subject = payload.get("sub")

        if not subject:
            raise unauthorized_exception

        staff_id = UUID(subject)

    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise unauthorized_exception

    staff = get_staff_by_id(db, staff_id)

    if staff is None or not staff.is_active:
        raise unauthorized_exception

    return staff
