"""FastAPI service managing student records, grades, and attendance."""
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Data API")


@app.post("/students", response_model=schemas.StudentOut)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)


@app.get("/students", response_model=list[schemas.StudentOut])
def list_students(db: Session = Depends(get_db)):
    return crud.list_students(db)


@app.get("/students/{student_id}", response_model=schemas.StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    if not crud.delete_student(db, student_id):
        raise HTTPException(status_code=404, detail="Student not found")
    return {"deleted": student_id}


@app.post("/students/{student_id}/grades", response_model=schemas.GradeOut)
def add_grade(student_id: int, grade: schemas.GradeCreate, db: Session = Depends(get_db)):
    if crud.get_student(db, student_id) is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return crud.add_grade(db, student_id, grade)


@app.get("/students/{student_id}/grades", response_model=list[schemas.GradeOut])
def list_grades(student_id: int, db: Session = Depends(get_db)):
    return crud.list_grades(db, student_id)


@app.post("/students/{student_id}/attendance", response_model=schemas.AttendanceOut)
def add_attendance(student_id: int, record: schemas.AttendanceCreate, db: Session = Depends(get_db)):
    if crud.get_student(db, student_id) is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return crud.add_attendance(db, student_id, record)


@app.get("/students/{student_id}/attendance", response_model=list[schemas.AttendanceOut])
def list_attendance(student_id: int, db: Session = Depends(get_db)):
    return crud.list_attendance(db, student_id)
