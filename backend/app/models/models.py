from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Enum, Boolean, Date
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum

class RoleEnum(str, enum.Enum):
    admin   = "admin"
    manager = "manager"
    employee = "employee"

class LeaveStatusEnum(str, enum.Enum):
    pending  = "pending"
    approved = "approved"
    rejected = "rejected"

class LeaveTypeEnum(str, enum.Enum):
    sick      = "sick"
    vacation  = "vacation"
    personal  = "personal"
    maternity = "maternity"

class Department(Base):
    __tablename__ = "departments"
    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String(100), unique=True, nullable=False)
    description = Column(Text, default="")
    created_at  = Column(DateTime, default=datetime.utcnow)
    employees   = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"
    id            = Column(Integer, primary_key=True, index=True)
    username      = Column(String(50), unique=True, nullable=False)
    email         = Column(String(100), unique=True, nullable=False)
    full_name     = Column(String(150), nullable=False)
    role          = Column(Enum(RoleEnum), default=RoleEnum.employee)
    position      = Column(String(100), default="")
    salary        = Column(Float, default=0.0)
    phone         = Column(String(20), default="")
    hire_date     = Column(Date, nullable=True)
    is_active     = Column(Boolean, default=True)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)
    hashed_password = Column(String(200), nullable=False)
    created_at    = Column(DateTime, default=datetime.utcnow)
    department    = relationship("Department", back_populates="employees")
    leave_requests = relationship("LeaveRequest", back_populates="employee", foreign_keys="LeaveRequest.employee_id")

class LeaveRequest(Base):
    __tablename__ = "leave_requests"
    id          = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    leave_type  = Column(Enum(LeaveTypeEnum), default=LeaveTypeEnum.vacation)
    start_date  = Column(Date, nullable=False)
    end_date    = Column(Date, nullable=False)
    reason      = Column(Text, default="")
    status      = Column(Enum(LeaveStatusEnum), default=LeaveStatusEnum.pending)
    reviewed_by = Column(Integer, ForeignKey("employees.id"), nullable=True)
    created_at  = Column(DateTime, default=datetime.utcnow)
    employee    = relationship("Employee", foreign_keys=[employee_id], back_populates="leave_requests")
    reviewer    = relationship("Employee", foreign_keys=[reviewed_by])

class Announcement(Base):
    __tablename__ = "announcements"
    id         = Column(Integer, primary_key=True, index=True)
    title      = Column(String(200), nullable=False)
    content    = Column(Text, nullable=False)
    author_id  = Column(Integer, ForeignKey("employees.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    author     = relationship("Employee")
