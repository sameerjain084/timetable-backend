from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.room import Room
from schemas.schemas import RoomCreate, RoomOut

router = APIRouter()

@router.get("/", response_model=list[RoomOut])
def get_all_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()

@router.post("/", response_model=RoomOut)
def add_room(data: RoomCreate, db: Session = Depends(get_db)):
    room = Room(**data.dict())
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

@router.delete("/{id}")
def delete_room(id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == id).first()
    db.delete(room)
    db.commit()
    return {"message": "Room deleted"}