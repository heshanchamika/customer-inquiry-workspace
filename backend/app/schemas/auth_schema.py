from pydantic import BaseModel, EmailStr


class StaffLogin(BaseModel):
    email: EmailStr
    password: str
