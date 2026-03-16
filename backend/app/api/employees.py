from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.models import Employee
from app.schemas.schemas import EmployeeOut, EmployeeUpdate
from app.services.auth_service import get_current_user

router = APIRouter()

@router.get("/me", response_model=EmployeeOut)
def get_me(current_user: Employee = Depends(get_current_user)):
    return current_user

@router.get("/", response_model=List[EmployeeOut])
def get_employees(
    department_id: Optional[int] = None,
    db: Session = Depends(get_db),
    _: Employee = Depends(get_current_user)
):
    q = db.query(Employee)
    if department_id:
        q = q.filter(Employee.department_id == department_id)
    return q.order_by(Employee.full_name).all()

@router.get("/{emp_id}", response_model=EmployeeOut)
def get_employee(emp_id: int, db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp: raise HTTPException(404, "Employee not found")
    return emp

@router.put("/{emp_id}", response_model=EmployeeOut)
def update_employee(emp_id: int, data: EmployeeUpdate, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp: raise HTTPException(404, "Employee not found")
    for k, v in data.dict(exclude_unset=True).items():
        setattr(emp, k, v)
    db.commit(); db.refresh(emp)
    return emp

@router.delete("/{emp_id}", status_code=204)
def delete_employee(emp_id: int, db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp: raise HTTPException(404, "Employee not found")
    db.delete(emp); db.commit()

@router.get("/stats/summary")
def stats(db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    employees = db.query(Employee).all()
    total_salary = sum(e.salary for e in employees)
    return {
        "total":        len(employees),
        "active":       sum(1 for e in employees if e.is_active),
        "inactive":     sum(1 for e in employees if not e.is_active),
        "total_salary": round(total_salary, 2),
        "avg_salary":   round(total_salary / len(employees), 2) if employees else 0,
    }
