
class Student:

    school = "PC Kinyanjui Technical Training Institute"

    def __init__(self, name, course):
        self.name = name
        self.course = course


student1 = Student("Edgar", "Computer Science")
student2 = Student("Brian", "Software Engineering")


print("Student 1:", student1.name)
print("Course:", student1.course)
print("School:", student1.school)

print()

print("Student 2:", student2.name)
print("Course:", student2.course)
print("School:", student2.school)
