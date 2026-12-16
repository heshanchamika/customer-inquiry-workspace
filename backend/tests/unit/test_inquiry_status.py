from app.enums.inquiry.status_enum import InquiryStatus
from app.services.inquiry_service import can_transition_status


def test_new_can_transition_to_in_progress():
    result = can_transition_status(InquiryStatus.NEW, InquiryStatus.IN_PROGRESS)

    assert result is True


def test_resolved_cannot_transition_to_new():
    result = can_transition_status(InquiryStatus.RESOLVED, InquiryStatus.NEW)

    assert result is False


def test_new_cannot_transition_to_resolved():
    result = can_transition_status(InquiryStatus.NEW, InquiryStatus.RESOLVED)

    assert result is False
