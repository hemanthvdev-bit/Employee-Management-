from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.models import Department, Employee
from app.schemas.schemas import DepartmentCreate, DepartmentOut
from app.services.auth_service import get_current_user

router = APIRouter()

@router.get("/", response_model=List[DepartmentOut])
def get_departments(db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    return db.query(Department).order_by(Department.name).all()

@router.post("/", response_model=DepartmentOut, status_code=201)
def create_department(data: DepartmentCreate, db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    dept = Department(name=data.name, description=data.description)
    db.add(dept); db.commit(); db.refresh(dept)
    return dept

@router.delete("/{dept_id}", status_code=204)
def delete_department(dept_id: int, db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    dept = db.query(Department).filter(Department.id == dept_id).first()
    if not dept: raise HTTPException(404, "Department not found")
    db.delete(dept); db.commit()
