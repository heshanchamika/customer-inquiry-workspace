import uuid

from sqlalchemy import Boolean, Column, DateTime, Enum, String, Uuid, func

from app.db.session import Base
from app.enums.staff.role_enum import StaffRole


class Staff(Base):
    __tablename__ = "staff"

    id = Column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
    )

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False,
    )

    full_name = Column(
        String(150),
        nullable=False,
    )

    hashed_password = Column(
        String(255),
        nullable=False,
    )

    role = Column(
        Enum(
            StaffRole,
            name="staff_role",
            native_enum=False,
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
        default=StaffRole.EMPLOYEE,
        server_default=StaffRole.EMPLOYEE.value,
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        server_default="true",
    )

    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
