from uuid import UUID

from sqlalchemy.orm import Session

from app.enums.inquiry.status_enum import InquiryStatus
from app.enums.staff.role_enum import StaffRole
from app.models.inquiry import Inquiry
from app.models.staff import Staff
from app.repositories.inquiry_repo import create_inquiry as create_inquiry_record
from app.repositories.inquiry_repo import get_inquiries as get_inquiry_records
from app.repositories.inquiry_repo import (
    get_inquiry_by_id,
    update_inquiry_status,
)


class InquiryNotFoundError(Exception):
    pass


class InquiryForbiddenError(Exception):
    pass


class InvalidStatusTransitionError(Exception):
    pass


ALLOWED_TRANSITIONS: dict[InquiryStatus, set[InquiryStatus]] = {
    InquiryStatus.NEW: {InquiryStatus.IN_PROGRESS},
    InquiryStatus.IN_PROGRESS: {InquiryStatus.RESOLVED},
    InquiryStatus.RESOLVED: {InquiryStatus.IN_PROGRESS},
}


def can_transition_status(current_status: InquiryStatus, new_status: InquiryStatus) -> bool:
    """Determine whether an inquiry can move from its current status to the requested status"""
    allowed_statuses = ALLOWED_TRANSITIONS[current_status]

    return new_status in allowed_statuses


def get_ownership_filter(current_staff: Staff) -> UUID | None:
    if current_staff.role == StaffRole.ADMIN:
        return None

    if current_staff.role == StaffRole.EMPLOYEE:
        return current_staff.id

    raise ValueError("Unsupported Staff Role")


def create_inquiry(
    db: Session,
    customer_name: str,
    email: str | None,
    phone: str | None,
    subject: str,
    description: str,
    assigned_staff_id: UUID,
) -> Inquiry:

    return create_inquiry_record(
        db=db,
        customer_name=customer_name,
        email=email,
        phone=phone,
        subject=subject,
        description=description,
        assigned_staff_id=assigned_staff_id,
    )


def list_inquiries(
    db: Session,
    current_staff: Staff,
    search: str | None = None,
    status_filter: InquiryStatus | None = None,
    skip: int = 0,
    limit: int = 5,
) -> list[Inquiry]:

    assigned_staff_id = get_ownership_filter(current_staff)

    return get_inquiry_records(
        db=db,
        search=search,
        status_filter=status_filter,
        skip=skip,
        limit=limit,
        assigned_staff_id=assigned_staff_id,
    )


def get_inquiry(
    db: Session,
    inquiry_id: UUID,
    current_staff: Staff,
) -> Inquiry:

    # Retrieve the inquiry
    inquiry = get_inquiry_by_id(db=db, inquiry_id=inquiry_id)

    # check whether inquiry exists
    if inquiry is None:
        raise InquiryNotFoundError("Inquiry not found.")

    # Admins can access every inquiry
    if current_staff.role == StaffRole.ADMIN:
        return inquiry

    # Employees can access only their own inquiries
    if current_staff.role == StaffRole.EMPLOYEE:
        if inquiry.assigned_staff_id != current_staff.id:
            raise InquiryForbiddenError("You do not have permission to access this inquiry")
        return inquiry

    raise ValueError("Unsupported Staff Role")


def change_inquiry_status(
    db: Session,
    inquiry_id: UUID,
    new_status: InquiryStatus,
    current_staff: Staff,
) -> Inquiry:

    inquiry = get_inquiry(
        db=db,
        inquiry_id=inquiry_id,
        current_staff=current_staff,
    )

    if not can_transition_status(
        inquiry.status,
        new_status,
    ):
        if inquiry.status == new_status:
            raise InvalidStatusTransitionError(f"Already in {new_status.value}.")
        else:
            raise InvalidStatusTransitionError(
                f"Cannot change inquiry status from {inquiry.status.value} to {new_status.value}."
            )

    return update_inquiry_status(
        db=db,
        inquiry=inquiry,
        new_status=new_status,
    )
