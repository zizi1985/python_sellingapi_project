from fastapi import APIRouter, HTTPException
from models.InstructorCreate import InstructorCreate, InstructorUpdate, InstructorOut
import crud.Instructor as crud

router = APIRouter(prefix="/instructors", tags=["instructors"])

@router.get("/", response_model=list)
async def list_instructors():
    return await crud.list_instructors()

@router.post("/", status_code=201)
async def create_instructor(payload: InstructorCreate):
    data = payload.dict()
    inserted_id = await crud.create_instructor(data)
    return {"id": inserted_id}

@router.get("/{id}")
async def get_instructor(id: str):
    doc = await crud.get_instructor(id)
    if not doc:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return doc

@router.put("/{id}")
async def update_instructor(id: str, payload: InstructorUpdate):
    updated = await crud.update_instructor(id, payload.dict(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return updated

@router.delete("/{id}")
async def delete_instructor(id: str):
    deleted = await crud.delete_instructor(id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return {"deleted": True}