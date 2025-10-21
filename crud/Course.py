from bson import ObjectId
from database import courses_coll
from typing import List, Optional, Dict

async def create_course(data: Dict):
    res = await courses_coll.insert_one(data)
    return str(res.inserted_id)

async def list_courses():
    cursor = courses_coll.find()
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        doc["instructor_id"] = str(doc["instructor_id"])
        items.append(doc)
    return items

async def get_course(course_id: str):
    doc = await courses_coll.find_one({"_id": ObjectId(course_id)})
    if not doc:
        return None
    doc["_id"] = str(doc["_id"])
    doc["instructor_id"] = str(doc["instructor_id"])
    return doc

async def update_course(course_id: str, data: Dict):
    if "instructor_id" in data:
        data["instructor_id"] = ObjectId(data["instructor_id"])
    await courses_coll.update_one({"_id": ObjectId(course_id)}, {"$set": data})
    return await get_course(course_id)

async def delete_course(course_id: str):
    res = await courses_coll.delete_one({"_id": ObjectId(course_id)})
    return res.deleted_count

async def get_courses_by_instructor(instructor_id: str):
    cursor = courses_coll.find({"instructor_id": ObjectId(instructor_id)})
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        doc["instructor_id"] = str(doc["instructor_id"])
        items.append(doc)
    return items