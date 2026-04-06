from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.subject import Subject
from schemas.schemas import SubjectCreate, SubjectOut

router = APIRouter()

@router.get("/", response_model=list[SubjectOut])
def get_all_subjects(db: Session = Depends(get_db)):
    return db.query(Subject).all()

@router.post("/", response_model=SubjectOut)
def add_subject(data: SubjectCreate, db: Session = Depends(get_db)):
    subject = Subject(**data.dict())
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return subject

@router.delete("/{id}")
def delete_subject(id: int, db: Session = Depends(get_db)):
    subject = db.query(Subject).filter(Subject.id == id).first()
    db.delete(subject)
    db.commit()
    return {"message": "Subject deleted"}