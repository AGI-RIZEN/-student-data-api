"""Flask microservice serving aggregated JSON analytics (average grades,
attendance rates, and a leaderboard) to an internal analytics dashboard.
Reads from the same SQLite database the FastAPI service writes to.
"""
from flask import Flask, jsonify
from sqlalchemy import func, select

from app import models
from app.database import SessionLocal

app = Flask(__name__)


@app.get("/analytics/summary")
def summary():
    db = SessionLocal()
    try:
        student_count = db.scalar(select(func.count(models.Student.id)))
        avg_score = db.scalar(select(func.avg(models.Grade.score))) or 0
        total_present = db.scalar(
            select(func.count(models.Attendance.id)).where(models.Attendance.status == "present")
        )
        total_records = db.scalar(select(func.count(models.Attendance.id))) or 1
        return jsonify({
            "student_count": student_count,
            "average_score": round(avg_score, 2),
            "attendance_rate": round(total_present / total_records, 3),
        })
    finally:
        db.close()


@app.get("/analytics/students/<int:student_id>")
def student_summary(student_id: int):
    db = SessionLocal()
    try:
        student = db.get(models.Student, student_id)
        if student is None:
            return jsonify({"error": "Student not found"}), 404

        avg_score = db.scalar(
            select(func.avg(models.Grade.score)).where(models.Grade.student_id == student_id)
        ) or 0
        by_subject = db.execute(
            select(models.Grade.subject, func.avg(models.Grade.score))
            .where(models.Grade.student_id == student_id)
            .group_by(models.Grade.subject)
        ).all()
        present = db.scalar(
            select(func.count(models.Attendance.id)).where(
                models.Attendance.student_id == student_id, models.Attendance.status == "present"
            )
        )
        total = db.scalar(
            select(func.count(models.Attendance.id)).where(models.Attendance.student_id == student_id)
        ) or 1

        return jsonify({
            "student_id": student_id,
            "name": f"{student.first_name} {student.last_name}",
            "average_score": round(avg_score, 2),
            "average_by_subject": {subject: round(avg, 2) for subject, avg in by_subject},
            "attendance_rate": round(present / total, 3),
        })
    finally:
        db.close()


@app.get("/analytics/leaderboard")
def leaderboard():
    db = SessionLocal()
    try:
        rows = db.execute(
            select(
                models.Student.id,
                models.Student.first_name,
                models.Student.last_name,
                func.avg(models.Grade.score).label("average_score"),
            )
            .join(models.Grade, models.Grade.student_id == models.Student.id)
            .group_by(models.Student.id)
            .order_by(func.avg(models.Grade.score).desc())
        ).all()

        return jsonify([
            {
                "student_id": row.id,
                "name": f"{row.first_name} {row.last_name}",
                "average_score": round(row.average_score, 2),
            }
            for row in rows
        ])
    finally:
        db.close()


if __name__ == "__main__":
    app.run(port=5001, debug=True)
