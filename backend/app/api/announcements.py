from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.models import Announcement, Employee
from app.schemas.schemas import AnnouncementCreate, AnnouncementOut
from app.services.auth_service import get_current_user

router = APIRouter()

@router.get("/", response_model=List[AnnouncementOut])
def get_announcements(db: Session = Depends(get_db), _: Employee = Depends(get_current_user)):
    return db.query(Announcement).order_by(Announcement.created_at.desc()).all()

@router.post("/", response_model=AnnouncementOut, status_code=201)
def create_announcement(data: AnnouncementCreate, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    ann = Announcement(title=data.title, content=data.content, author_id=current_user.id)
    db.add(ann); db.commit(); db.refresh(ann)
    return ann

@router.delete("/{ann_id}", status_code=204)
def delete_announcement(ann_id: int, db: Session = Depends(get_db), current_user: Employee = Depends(get_current_user)):
    ann = db.query(Announcement).filter(Announcement.id == ann_id, Announcement.author_id == current_user.id).first()
    if not ann: raise HTTPException(404, "Announcement not found")
    db.delete(ann); db.commit()
