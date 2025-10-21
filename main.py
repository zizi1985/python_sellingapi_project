from fastapi import FastAPI
from routers import Instructor, Course, Student, Enrollment

app = FastAPI(title="Course Selling API")

app.include_router(Instructor.router)
app.include_router(Course.router)
app.include_router(Student.router)
app.include_router(Enrollment.router)

@app.get("/")
async def root():
    return {"message": "Course Selling API is up. See /docs for API docs."}