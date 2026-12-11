"""Database operations for students, grades, and attendance."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import models, schemas


def create_student(db: Session, student: schemas.StudentCreate) -> models.Student:
    obj = models.Student(**student.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_students(db: Session) -> list[models.Student]:
    return list(db.scalars(select(models.Student)))


def get_student(db: Session, student_id: int) -> models.Student | None:
    return db.get(models.Student, student_id)


def delete_student(db: Session, student_id: int) -> bool:
    obj = db.get(models.Student, student_id)
    if obj is None:
        return False
    db.delete(obj)
    db.commit()
    return True


def add_grade(db: Session, student_id: int, grade: schemas.GradeCreate) -> models.Grade:
    obj = models.Grade(student_id=student_id, **grade.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_grades(db: Session, student_id: int) -> list[models.Grade]:
    stmt = select(models.Grade).where(models.Grade.student_id == student_id)
    return list(db.scalars(stmt))


def add_attendance(db: Session, student_id: int, record: schemas.AttendanceCreate) -> models.Attendance:
    obj = models.Attendance(student_id=student_id, **record.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def list_attendance(db: Session, student_id: int) -> list[models.Attendance]:
    stmt = select(models.Attendance).where(models.Attendance.student_id == student_id)
    return list(db.scalars(stmt))
