from datetime import datetime
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)

from app.enums.inquiry.status_enum import InquiryStatus


class InquiryCreate(BaseModel):
    customer_name: str = Field(
        min_length=2,
        max_length=150,
    )

    email: EmailStr | None = None

    phone: str | None = Field(
        default=None,
        max_length=30,
    )

    subject: str = Field(
        min_length=3,
        max_length=255,
    )

    description: str = Field(
        min_length=10,
        max_length=5000,
    )

    @field_validator(
        "customer_name",
        "phone",
        "subject",
        "description",
        mode="before",
    )
    @classmethod
    def trim_text(cls, value):
        if isinstance(value, str):
            return value.strip()

        return value

    @field_validator("customer_name")
    @classmethod
    def validate_customer_name(cls, value: str) -> str:
        if not value:
            raise ValueError("Customer name cannot be blank.")

        return value

    @field_validator("subject")
    @classmethod
    def validate_subject(cls, value: str) -> str:
        if not value:
            raise ValueError("Subject cannot be blank.")

        return value

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str) -> str:
        if not value:
            raise ValueError("Description cannot be blank.")

        return value

    @model_validator(mode="after")
    def validate_contact_method(self):
        if not self.email and not self.phone:
            raise ValueError("At least one contact method (email or phone) is required.")

        return self


class InquiryResponse(BaseModel):
    id: UUID
    customer_name: str
    email: str | None
    phone: str | None
    subject: str
    description: str
    status: InquiryStatus
    assigned_staff_id: UUID | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class InquiryStatusUpdate(BaseModel):
    status: InquiryStatus
