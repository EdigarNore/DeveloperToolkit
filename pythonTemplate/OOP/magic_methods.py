
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} scored {self.marks} marks."

    def __len__(self):
        return len(self.name)

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.marks == other.marks


student1 = Student("Edgar", 85)
student2 = Student("Brian", 85)

print(student1)
print("Name length:", len(student1))

print("Do both students have equal marks?", student1 == student2)
