import weakref
import gc


class Student:
    def __init__(self, name):
        self.name = name


# Create a student object
student = Student("Edgar")

# Create a weak reference to the student
student_reference = weakref.ref(student)

print("Before deletion:")
print(student_reference().name)

# Remove the strong reference
del student

# Ask Python to run garbage collection
gc.collect()

print("\nAfter deletion:")
print(student_reference())
