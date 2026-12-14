from enum import StrEnum


class InquiryStatus(str, StrEnum):
    NEW = ("new",)
    IN_PROGRESS = ("in_progress",)
    RESOLVED = "resolved"
