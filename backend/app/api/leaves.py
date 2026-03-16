from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.models import LeaveRequest, Employee
from app.schemas.schemas import LeaveCreate, LeaveUpdate, LeaveOut
from app.services.auth_service import get_current_user

router = APIRouter()

@router.get("/", response_model=List[LeaveOut])
def get_leaves(db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    return db.query(LeaveRequest).filter(LeaveRequest.employee_id == current_user.id).order_by(LeaveRequest.created_at.desc()).all()

@router.get("/all", response_model=List[LeaveOut])
def get_all_leaves(db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    return db.query(LeaveRequest).order_by(LeaveRequest.created_at.desc()).all()

@router.post("/", response_model=LeaveOut, status_code=201)
def create_leave(data: LeaveCreate, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    if data.end_date < data.start_date:
        raise HTTPException(400, "End date must be after start date")
    leave = LeaveRequest(**data.dict(), employee_id=current_user.id)
    db.add(leave); db.commit(); db.refresh(leave)
    return leave

@router.put("/{leave_id}", response_model=LeaveOut)
def update_leave_status(leave_id: int, data: LeaveUpdate, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave: raise HTTPException(404, "Leave request not found")
    leave.status = data.status
    leave.reviewed_by = current_user.id
    db.commit(); db.refresh(leave)
    return leave

@router.delete("/{leave_id}", status_code=204)
def delete_leave(leave_id: int, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id, LeaveRequest.employee_id == current_user.id).first()
    if not leave: raise HTTPException(404, "Leave request not found")
    db.delete(leave); db.commit()

@router.get("/stats/summary")
def leave_stats(db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    leaves = db.query(LeaveRequest).all()
    return {
        "total":    len(leaves),
        "pending":  sum(1 for l in leaves if l.status == "pending"),
        "approved": sum(1 for l in leaves if l.status == "approved"),
        "rejected": sum(1 for l in leaves if l.status == "rejected"),
    }
