class StudentManager:

    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(f"{student.name} registered successfully.")

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def display_all_students(self):
        if not self.students:
            print("No students registered.")
            return

        for student in self.students:
            student.display_details()

    def remove_student(self, student_id):
        student = self.find_student(student_id)

        if student:
            self.students.remove(student)
            print(f"{student.name} removed successfully.")
        else:
            print("Student not found.")
