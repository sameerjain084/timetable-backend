from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.faculty import Faculty
from schemas.schemas import FacultyCreate, FacultyOut

router = APIRouter()

@router.get("/", response_model=list[FacultyOut])
def get_all_faculty(db: Session = Depends(get_db)):
    return db.query(Faculty).all()

@router.post("/", response_model=FacultyOut)
def add_faculty(data: FacultyCreate, db: Session = Depends(get_db)):
    faculty = Faculty(**data.dict())
    db.add(faculty)
    db.commit()
    db.refresh(faculty)
    return faculty

@router.put("/{id}/leave")
def toggle_leave(id: int, db: Session = Depends(get_db)):
    faculty = db.query(Faculty).filter(Faculty.id == id).first()
    faculty.on_leave = not faculty.on_leave
    db.commit()
    return {"message": "Leave status updated", "on_leave": faculty.on_leave}

@router.delete("/{id}")
def delete_faculty(id: int, db: Session = Depends(get_db)):
    faculty = db.query(Faculty).filter(Faculty.id == id).first()
    db.delete(faculty)
    db.commit()
    return {"message": "Faculty deleted"}