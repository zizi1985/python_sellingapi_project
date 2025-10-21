from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "course_db")

client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]

instructors_coll = db["instructors"]
courses_coll = db["courses"]
students_coll = db["students"]
enrollments_coll = db["enrollments"]