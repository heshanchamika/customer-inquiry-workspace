from uuid import UUID

from sqlalchemy.orm import Session

from app.enums.staff.role_enum import StaffRole
from app.models.staff import Staff


def get_staff_by_email(db: Session, email: str) -> Staff | None:
    return db.query(Staff).filter(Staff.email == email).first()


def get_staff_by_id(db: Session, staff_id: UUID) -> Staff | None:
    return db.query(Staff).filter(Staff.id == staff_id).first()


def create_staff(
    db: Session,
    email: str,
    full_name: str,
    hashed_password: str,
    role: StaffRole = StaffRole.EMPLOYEE,
) -> Staff:
    staff = Staff(
        email=email,
        full_name=full_name,
        hashed_password=hashed_password,
        role=role,
    )

    db.add(staff)
    db.commit()
    db.refresh(staff)

    return staff
