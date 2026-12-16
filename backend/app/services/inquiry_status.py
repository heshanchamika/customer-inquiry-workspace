from app.enums.inquiry.status import InquiryStatus

ALLOWED_TRANSITIONS: dict[InquiryStatus, set[InquiryStatus]] = {
    InquiryStatus.NEW: {InquiryStatus.IN_PROGRESS},
    InquiryStatus.IN_PROGRESS: {InquiryStatus.RESOLVED},
    InquiryStatus.RESOLVED: {InquiryStatus.IN_PROGRESS},
}


def can_transition_status(current_status: InquiryStatus, new_status: InquiryStatus) -> bool:
    """Determine whether an inquiry can move from its current status to the requested status"""
    allowed_statuses = ALLOWED_TRANSITIONS[current_status]
    
    return new_status in allowed_statuses