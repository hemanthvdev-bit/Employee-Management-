from pydantic import BaseModel, EmailStr
from datetime import datetime, date
from typing import Optional, List
from app.models.models import RoleEnum, LeaveStatusEnum, LeaveTypeEnum

# Auth
class Token(BaseModel):
    access_token: str
    token_type: str

# Department
class DepartmentCreate(BaseModel):
    name: str
    description: Optional[str] = ""

class DepartmentOut(BaseModel):
    id: int
    name: str
    description: str
    created_at: datetime
    class Config:
        from_attributes = True

# Employee
class EmployeeCreate(BaseModel):
    username: str
    email: EmailStr
    full_name: str
    password: str
    role: Optional[RoleEnum] = RoleEnum.employee
    position: Optional[str] = ""
    salary: Optional[float] = 0.0
    phone: Optional[str] = ""
    hire_date: Optional[date] = None
    department_id: Optional[int] = None

class EmployeeUpdate(BaseModel):
    full_name: Optional[str] = None
    position: Optional[str] = None
    salary: Optional[float] = None
    phone: Optional[str] = None
    hire_date: Optional[date] = None
    department_id: Optional[int] = None
    is_active: Optional[bool] = None

class EmployeeOut(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    role: RoleEnum
    position: str
    salary: float
    phone: str
    hire_date: Optional[date]
    is_active: bool
    department_id: Optional[int]
    department: Optional[DepartmentOut]
    created_at: datetime
    class Config:
        from_attributes = True

# Leave
class LeaveCreate(BaseModel):
    leave_type: LeaveTypeEnum
    start_date: date
    end_date: date
    reason: Optional[str] = ""

class LeaveUpdate(BaseModel):
    status: LeaveStatusEnum

class LeaveOut(BaseModel):
    id: int
    employee_id: int
    leave_type: LeaveTypeEnum
    start_date: date
    end_date: date
    reason: str
    status: LeaveStatusEnum
    reviewed_by: Optional[int]
    created_at: datetime
    class Config:
        from_attributes = True

# Announcement
class AnnouncementCreate(BaseModel):
    title: str
    content: str

class AnnouncementOut(BaseModel):
    id: int
    title: str
    content: str
    author_id: int
    created_at: datetime
    class Config:
        from_attributes = True
