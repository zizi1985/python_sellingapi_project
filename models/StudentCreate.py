from pydantic import BaseModel, Field
from typing import Optional

## can enroll in many courses
class StudentCreate(BaseModel):
    name: str
    email: Optional[str] = None

class StudentUpdate(BaseModel):
    name: Optional[str]
    email: Optional[str]

class StudentOut(BaseModel):
    id: str = Field(..., alias="_id")
    name: str
    email: Optional[str]