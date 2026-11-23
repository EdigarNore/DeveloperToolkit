
class Student:

    def __init__(self, name, course, level):
        self.name = name
        self.course = course
        self.level = level

    def display_details(self):
        print("Student Name:", self.name)
        print("Course:", self.course)
        print("Level:", self.level)


student1 = Student("Edgar", "Computer Science", 6)
student2 = Student("Brian", "Software Engineering", 5)

student1.display_details()

print()

student2.display_details()
