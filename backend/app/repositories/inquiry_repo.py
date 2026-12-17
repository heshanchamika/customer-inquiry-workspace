from uuid import UUID

from sqlalchemy.orm import Session

from app.enums.inquiry.status_enum import InquiryStatus
from app.models.inquiry import Inquiry


def create_inquiry(
    db: Session,
    customer_name: str,
    email: str | None,
    phone: str | None,
    subject: str,
    description: str,
    assigned_staff_id: UUID,
) -> Inquiry:

    inquiry = Inquiry(
        customer_name=customer_name,
        email=email,
        phone=phone,
        subject=subject,
        description=description,
        status=InquiryStatus.NEW,
        assigned_staff_id=assigned_staff_id,
    )

    db.add(inquiry)
    db.commit()
    db.refresh(inquiry)

    return inquiry


def get_inquiries(
    db: Session,
    search: str | None = None,
    status_filter: InquiryStatus | None = None,
    skip: int = 0,
    limit: int = 5,
    assigned_staff_id: UUID | None = None,
) -> list[Inquiry]:

    query = db.query(Inquiry)

    # Ownership filter
    if assigned_staff_id is not None:
        query = query.filter(Inquiry.assigned_staff_id == assigned_staff_id)

    # Search filter
    if search:
        search_term = f"%{search.strip()}%"

        query = query.filter(
            (Inquiry.customer_name.ilike(search_term))
            | (Inquiry.email.ilike(search_term))
            | (Inquiry.phone.ilike(search_term))
            | (Inquiry.subject.ilike(search_term))
        )
    # Status filter
    if status_filter:
        query = query.filter(Inquiry.status == status_filter)

    return query.order_by(Inquiry.created_at.desc()).offset(skip).limit(limit).all()


def get_inquiry_by_id(
    db: Session,
    inquiry_id: UUID,
    assigned_staff_id: UUID | None = None,
) -> Inquiry | None:

    query = db.query(Inquiry).filter(Inquiry.id == inquiry_id)

    if assigned_staff_id is not None:
        query = query.filter(Inquiry.assigned_staff_id == assigned_staff_id)

    return query.first()


def update_inquiry_status(
    db: Session,
    inquiry: Inquiry,
    new_status: InquiryStatus,
) -> Inquiry:

    inquiry.status = new_status

    db.commit()
    db.refresh(inquiry)

    return inquiry
