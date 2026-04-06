from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.db import Base, engine
from routes import faculty, rooms, subjects, timetable

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Timetable Generator API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(faculty.router, prefix="/api/faculty", tags=["Faculty"])
app.include_router(rooms.router, prefix="/api/rooms", tags=["Rooms"])
app.include_router(subjects.router, prefix="/api/subjects", tags=["Subjects"])
app.include_router(timetable.router, prefix="/api/timetable", tags=["Timetable"])

@app.get("/")
def root():
    return {"status": "✅ Timetable API is running"}