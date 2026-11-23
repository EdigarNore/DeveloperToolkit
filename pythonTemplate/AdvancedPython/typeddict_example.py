from typing import TypedDict


class Student(TypedDict):
    student_id: int
    name: str
    age: int
    average: float


# Create a student dictionary
student: Student = {
    "student_id": 1,
    "name": "Edgar",
    "age": 20,
    "average": 85.5
}


# Access student information
print("Student ID:", student["student_id"])
print("Name:", student["name"])
print("Age:", student["age"])
print("Average:", student["average"])
