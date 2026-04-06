from pydantic import BaseModel
from typing import Optional

class FacultyCreate(BaseModel):
    name: str
    department: str
    subjects: str
    max_hours: Optional[int] = 20
    on_leave: Optional[bool] = False

class FacultyOut(FacultyCreate):
    id: int
    class Config:
        orm_mode = True

class RoomCreate(BaseModel):
    number: str
    capacity: int
    room_type: Optional[str] = "Classroom"
    is_available: Optional[bool] = True

class RoomOut(RoomCreate):
    id: int
    class Config:
        orm_mode = True

class SubjectCreate(BaseModel):
    name: str
    code: str
    department: str
    hours_per_week: Optional[int] = 3
    requires_lab: Optional[bool] = False

class SubjectOut(SubjectCreate):
    id: int
    class Config:
        orm_mode = True

class TimetableEntryOut(BaseModel):
    id: int
    subject: str
    faculty: str
    room: str
    day: str
    period: int
    department: str
    section: str
    class Config:
        orm_mode = True

class GenerateRequest(BaseModel):
    subjects: list
    faculty: list
    rooms: list
    section: Optional[str] = "A"
    department: Optional[str] = "CSE"