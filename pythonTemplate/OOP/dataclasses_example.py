
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    course: str
    marks: float

    def display_details(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("Marks:", self.marks)


student1 = Student("Edgar", "Computer Science", 85)

student1.display_details()

# Dataclasses also provide automatic object representation
print(student1)
