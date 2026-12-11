"""Pydantic schemas used for request validation and response serialization."""
from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr


class StudentCreate(BaseModel):
    first_name: str
    last_name: str
    grade_level: int
    email: EmailStr


class StudentOut(StudentCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int


class GradeCreate(BaseModel):
    subject: str
    score: float
    recorded_on: date


class GradeOut(GradeCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    student_id: int


class AttendanceCreate(BaseModel):
    date: date
    status: Literal["present", "absent", "late"]


class AttendanceOut(AttendanceCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    student_id: int
