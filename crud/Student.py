from bson import ObjectId
from database import students_coll
from typing import List, Optional, Dict

async def create_student(data: Dict):
    res = await students_coll.insert_one(data)
    return str(res.inserted_id)

async def list_students():
    cursor = students_coll.find()
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(doc)
    return items

async def get_student(student_id: str):
    doc = await students_coll.find_one({"_id": ObjectId(student_id)})
    if not doc:
        return None
    doc["_id"] = str(doc["_id"])
    return doc

async def update_student(student_id: str, data: Dict):
    await students_coll.update_one({"_id": ObjectId(student_id)}, {"$set": data})
    return await get_student(student_id)

async def delete_student(student_id: str):
    res = await students_coll.delete_one({"_id": ObjectId(student_id)})
    return res.deleted_count