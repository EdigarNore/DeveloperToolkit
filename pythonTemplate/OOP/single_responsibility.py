
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


class StudentReport:
    def display_report(self, student):
        print("Student:", student.name)
        print("Marks:", student.marks)


class StudentRepository:
    def save_student(self, student):
        print(f"Saving {student.name} to the database...")


student = Student("Edgar", 85)

report = StudentReport()
repository = StudentRepository()

report.display_report(student)
repository.save_student(student)
