from fastapi import APIRouter, HTTPException
from models.CourseCreate import CourseCreate, CourseUpdate
import crud.Course as crud

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("/", response_model=list)
async def list_courses():
    return await crud.list_courses()

@router.post("/", status_code=201)
async def create_course(payload: CourseCreate):
    data = payload.dict()
    # convert instructor_id to ObjectId in crud layer
    data["instructor_id"] = data["instructor_id"]
    inserted_id = await crud.create_course(data)
    return {"id": inserted_id}

@router.get("/{id}")
async def get_course(id: str):
    doc = await crud.get_course(id)
    if not doc:
        raise HTTPException(status_code=404, detail="Course not found")
    return doc

@router.put("/{id}")
async def update_course(id: str, payload: CourseUpdate):
    updated = await crud.update_course(id, payload.dict(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated

@router.delete("/{id}")
async def delete_course(id: str):
    deleted = await crud.delete_course(id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"deleted": True}

@router.get("/by-instructor/{instructor_id}")
async def get_by_instructor(instructor_id: str):
    return await crud.get_courses_by_instructor(instructor_id)
