
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self._marks = value
        else:
            raise ValueError("Marks must be between 0 and 100.")


student = Student("Edgar", 85)

print("Student:", student.name)
print("Marks:", student.marks)

student.marks = 92

print("Updated Marks:", student.marks)
