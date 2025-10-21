from fastapi import APIRouter, HTTPException
from models.EnrollmentCreate import EnrollmentCreate
import crud.Enrollment as crud

router = APIRouter(prefix="/enrollments", tags=["enrollments"])

@router.get("/", response_model=list)
async def list_enrollments():
    return await crud.list_enrollments()

@router.post("/", status_code=201)
async def enroll(payload: EnrollmentCreate):
    inserted = await crud.create_enrollment(payload.student_id, payload.course_id)
    return {"id": inserted}

@router.delete("/{id}")
async def delete_enrollment(id: str):
    deleted = await crud.delete_enrollment(id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"deleted": True}

@router.get("/students/{student_id}/courses")
async def get_student_courses(student_id: str):
    course_ids = await crud.get_courses_by_student(student_id)
    return {"course_ids": course_ids}

@router.get("/courses/{course_id}/students")
async def get_course_students(course_id: str):
    student_ids = await crud.get_students_by_course(course_id)
    return {"student_ids": student_ids}
