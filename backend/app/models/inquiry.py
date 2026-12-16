import uuid

from sqlalchemy import (
    Column,
    DateTime,
    Enum,
    ForeignKey,
    String,
    Text,
    Uuid,
    func,
)

from app.db.session import Base
from app.enums.inquiry.status_enum import InquiryStatus


class Inquiry(Base):
    __tablename__ = "inquiries"

    id = Column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
    )

    customer_name = Column(String(150), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(30), nullable=True)
    subject = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)

    status = Column(
        Enum(
            InquiryStatus,
            name="inquiry_status",
            native_enum=False,
            values_callable=lambda enum: [item.value for item in enum],
        ),
        nullable=False,
        default=InquiryStatus.NEW,
        server_default=InquiryStatus.NEW.value,
    )

    assigned_staff_id = Column(
        Uuid(as_uuid=True), ForeignKey("staff.id", ondelete="RESTRICT"), nullable=False, index=True
    )

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
