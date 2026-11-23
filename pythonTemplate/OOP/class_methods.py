
class Student:

    school = "PC Kinyanjui Technical Training Institute"
    student_count = 0

    def __init__(self, name, course):
        self.name = name
        self.course = course

        Student.student_count += 1

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school

    @classmethod
    def display_student_count(cls):
        print("Total Students:", cls.student_count)


student1 = Student("Edgar", "Computer Science")
student2 = Student("Brian", "Software Engineering")

print("Original School:", Student.school)

Student.change_school("Nairobi Technical Institute")

print("Updated School:", Student.school)

Student.display_student_count()
