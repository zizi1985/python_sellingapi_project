from bson import ObjectId
from database import instructors_coll, courses_coll
from typing import List, Optional, Dict

async def create_instructor(data: Dict):
    res = await instructors_coll.insert_one(data)
    return str(res.inserted_id)

async def list_instructors():
    cursor = instructors_coll.find()
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(doc)
    return items

async def get_instructor(instructor_id: str) -> Optional[Dict]:
    doc = await instructors_coll.find_one({"_id": ObjectId(instructor_id)})
    if not doc:
        return None
    doc["_id"] = str(doc["_id"])
    return doc

async def update_instructor(instructor_id: str, data: Dict):
    await instructors_coll.update_one({"_id": ObjectId(instructor_id)}, {"$set": data})
    return await get_instructor(instructor_id)

async def delete_instructor(instructor_id: str):
    # optionally delete related courses? For simplicity, don't cascade here
    res = await instructors_coll.delete_one({"_id": ObjectId(instructor_id)})
    return res.deleted_count