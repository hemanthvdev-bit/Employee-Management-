from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Employee
from app.schemas.schemas import Token, EmployeeCreate, EmployeeOut
from app.services.auth_service import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register", response_model=EmployeeOut, status_code=201)
def register(data: EmployeeCreate, db: Session = Depends(get_db)):
    if db.query(Employee).filter(Employee.email == data.email).first():
        raise HTTPException(400, "Email already registered")
    if db.query(Employee).filter(Employee.username == data.username).first():
        raise HTTPException(400, "Username taken")
    emp = Employee(
        username=data.username, email=data.email, full_name=data.full_name,
        role=data.role, position=data.position, salary=data.salary,
        phone=data.phone, hire_date=data.hire_date, department_id=data.department_id,
        hashed_password=hash_password(data.password)
    )
    db.add(emp); db.commit(); db.refresh(emp)
    return emp

@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(Employee).filter(Employee.username == form.username).first()
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    return {"access_token": create_access_token({"sub": user.username}), "token_type": "bearer"}
