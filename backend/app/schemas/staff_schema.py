from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.enums.staff.role_enum import StaffRole


class StaffResponse(BaseModel):
    id: UUID
    email: str
    full_name: str
    role: StaffRole
    is_active: bool
    
    model_config = ConfigDict(from_attributes=True)