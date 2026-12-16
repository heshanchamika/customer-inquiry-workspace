from enum import Enum


class StaffRole(str, Enum):
    ADMIN = "admin"
    EMPLOYEE = "employee"