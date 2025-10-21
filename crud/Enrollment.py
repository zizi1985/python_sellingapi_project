from bson import ObjectId
from database import enrollments_coll
from typing import List, Optional, Dict
from datetime import datetime

async def create_enrollment(student_id: str, course_id: str):
    payload = {
        "student_id": ObjectId(student_id),
        "course_id": ObjectId(course_id),
        "enrolled_at": datetime.utcnow().isoformat()
    }
    res = await enrollments_coll.insert_one(payload)
    return str(res.inserted_id)

async def list_enrollments():
    cursor = enrollments_coll.find()
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        doc["student_id"] = str(doc["student_id"])
        doc["course_id"] = str(doc["course_id"])
        items.append(doc)
    return items

async def delete_enrollment(enrollment_id: str):
    res = await enrollments_coll.delete_one({"_id": ObjectId(enrollment_id)})
    return res.deleted_count

async def get_courses_by_student(student_id: str):
    cursor = enrollments_coll.find({"student_id": ObjectId(student_id)})
    course_ids = []
    async for doc in cursor:
        course_ids.append(str(doc["course_id"]))
    return course_ids

async def get_students_by_course(course_id: str):
    cursor = enrollments_coll.find({"course_id": ObjectId(course_id)})
    student_ids = []
    async for doc in cursor:
        student_ids.append(str(doc["student_id"]))
    return student_ids