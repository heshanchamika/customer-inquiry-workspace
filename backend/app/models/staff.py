import uuid

from sqlalchemy import Boolean, Column, DateTime, String, Uuid, func

from app.db.session import Base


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

    is_active = Column(
        Boolean,
        nullable=False,
        default=True,
        server_default="true",
    )

    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
