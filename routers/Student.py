from fastapi import APIRouter, HTTPException
from models.StudentCreate import StudentCreate, StudentUpdate
import crud.Student as crud

router = APIRouter(prefix="/students", tags=["students"])

@router.get("/", response_model=list)
async def list_students():
    return await crud.list_students()

@router.post("/", status_code=201)
async def create_student(payload: StudentCreate):
    inserted = await crud.create_student(payload.dict())
    return {"id": inserted}

@router.get("/{id}")
async def get_student(id: str):
    doc = await crud.get_student(id)
    if not doc:
        raise HTTPException(status_code=404, detail="Student not found")
    return doc

@router.put("/{id}")
async def update_student(id: str, payload: StudentUpdate):
    updated = await crud.update_student(id, payload.dict(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated

@router.delete("/{id}")
async def delete_student(id: str):
    deleted = await crud.delete_student(id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"deleted": True}
