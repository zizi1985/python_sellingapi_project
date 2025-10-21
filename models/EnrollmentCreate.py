from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

## connects a student to a course, includes timestamp
class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: str
    timestamp: datetime

class EnrollmentOut(BaseModel):
    id: str = Field(..., alias="_id")
    student_id: str
    course_id: str
    enrolled_at: str
    created_at: datetime