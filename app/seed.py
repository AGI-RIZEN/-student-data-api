"""Seeds the SQLite database with sample students, grades, and attendance
so the API and analytics feed have data to serve out of the box.
"""
import random
from datetime import date, timedelta

from app import models
from app.database import Base, SessionLocal, engine

RNG = random.Random(7)
SUBJECTS = ["Math", "Science", "English", "History"]
STATUSES = ["present", "present", "present", "present", "late", "absent"]

STUDENTS = [
    ("Ava", "Johnson", 9, "ava.johnson@example.edu"),
    ("Liam", "Smith", 9, "liam.smith@example.edu"),
    ("Noah", "Williams", 10, "noah.williams@example.edu"),
    ("Emma", "Brown", 10, "emma.brown@example.edu"),
    ("Olivia", "Davis", 11, "olivia.davis@example.edu"),
]


def seed() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(models.Student).count() > 0:
            print("Database already seeded, skipping.")
            return

        start = date(2024, 9, 1)
        for first, last, level, email in STUDENTS:
            student = models.Student(first_name=first, last_name=last, grade_level=level, email=email)
            db.add(student)
            db.flush()

            for subject in SUBJECTS:
                for week in range(4):
                    db.add(models.Grade(
                        student_id=student.id,
                        subject=subject,
                        score=round(RNG.uniform(65, 100), 1),
                        recorded_on=start + timedelta(weeks=week),
                    ))

            for day in range(20):
                db.add(models.Attendance(
                    student_id=student.id,
                    date=start + timedelta(days=day),
                    status=RNG.choice(STATUSES),
                ))

        db.commit()
        print(f"Seeded {len(STUDENTS)} students with grades and attendance.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
