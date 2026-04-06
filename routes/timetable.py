from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.timetable import TimetableEntry
from schemas.schemas import GenerateRequest
from algorithm.genetic import run_genetic_algorithm
from algorithm.conflict import detect_conflicts
from algorithm.fitness import calculate_fitness

router = APIRouter()

@router.post("/generate")
def generate_timetable(data: GenerateRequest, db: Session = Depends(get_db)):
    timetable = run_genetic_algorithm(
        data.subjects,
        data.faculty,
        data.rooms
    )
    conflicts = detect_conflicts(timetable)
    fitness = calculate_fitness(timetable)

    # Save to DB
    db.query(TimetableEntry).delete()  # clear old
    for entry in timetable:
        row = TimetableEntry(
            subject=entry["subject"],
            faculty=entry["faculty"],
            room=entry["room"],
            day=entry["day"],
            period=entry["period"],
            department=data.department,
            section=data.section
        )
        db.add(row)
    db.commit()

    return {
        "timetable": timetable,
        "conflicts": conflicts,
        "conflict_count": len(conflicts),
        "fitness_score": round(fitness, 3),
        "status": "success"
    }

@router.get("/")
def get_timetable(db: Session = Depends(get_db)):
    entries = db.query(TimetableEntry).all()
    return entries

@router.post("/resolve")
def resolve_conflicts(data: dict):
    timetable = data["timetable"]
    for gene in timetable:
        gene["period"] = (gene["period"] % 8) + 1
    conflicts = detect_conflicts(timetable)
    return {
        "timetable": timetable,
        "conflicts": conflicts,
        "status": "resolved"
    }