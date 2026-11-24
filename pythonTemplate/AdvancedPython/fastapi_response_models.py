from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Data received from the client
class StudentCreate(BaseModel):
    name: str
    age: int
    email: str


# Data returned to the client
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int


@app.post("/students", response_model=StudentResponse)
def create_student(student: StudentCreate):

    # Simulate saving a student in a database
    saved_student = {
        "id": 101,
        "name": student.name,
        "age": student.age,
        "email": student.email
    }

    return saved_student
