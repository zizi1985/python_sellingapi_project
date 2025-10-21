from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class InstructorCreate(BaseModel):
    name: str
    bio: Optional[str] = None
    email: Optional[str] = None

class InstructorUpdate(BaseModel):
    name: Optional[str]
    bio: Optional[str]
    email: Optional[str]

class InstructorOut(BaseModel):
    id: str = Field(..., alias="_id")
    name: str
    bio: Optional[str] = None
    email: Optional[str] = None



