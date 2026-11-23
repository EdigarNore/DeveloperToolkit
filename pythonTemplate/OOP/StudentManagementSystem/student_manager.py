from exceptions import (
    StudentNotFoundError,
    DuplicateStudentError
)


class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, student):
        existing_student = self.find_student(student.student_id)

        if existing_student:
            raise DuplicateStudentError(
                f"Student ID {student.student_id} already exists."
            )

        self.students.append(student)
        print(f"{student.name} registered successfully.")

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def get_student(self, student_id):
        student = self.find_student(student_id)

        if student is None:
            raise StudentNotFoundError(
                f"Student ID {student_id} was not found."
            )

        return student

    def display_all_students(self):
        if not self.students:
            print("No students registered.")
            return

        for student in self.students:
            student.display_details()

    def remove_student(self, student_id):
        student = self.get_student(student_id)

        self.students.remove(student)
        print(f"{student.name} removed successfully.")
