from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    department: str
    marks: float
    phone: str | None = None

class StudentResponse(BaseModel):
    student_id: int
    name: str
    age: int
    department: str
    marks: float
    phone: str | None = None

students = {}

@app.post("/students", response_model = StudentResponse, status_code = status.HTTP_201_CREATED)
def create_student(student: Student):
    student_id = len(students) + 1
    student_data = {
        "student_id": student_id,
        **student.model_dump()
    }
    students[student_id] = student_data
    return student_data

@app.get("/students/{student_id}", response_model = StudentResponse)
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )
    else:
        return students[student_id]