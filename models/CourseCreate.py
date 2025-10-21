from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    instructor_id: str

class CourseUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    instructor_id: Optional[str]

#Pydentic model
class CourseOut(BaseModel):
    id: str = Field(..., alias="_id")
    title: str
    description: Optional[str]
    instructor_id: str


## Belong to one instructor
## can have many enrolled student

