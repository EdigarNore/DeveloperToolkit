import sys


# Normal Python class
class NormalStudent:

    def __init__(self, name, age):
        self.name = name
        self.age = age


# Optimized class using __slots__
class OptimizedStudent:

    __slots__ = ("name", "age")

    def __init__(self, name, age):
        self.name = name
        self.age = age


# Create objects
normal_student = NormalStudent("Edgar", 21)
optimized_student = OptimizedStudent("Edgar", 21)


# Compare memory usage
print(
    "Normal object size:",
    sys.getsizeof(normal_student),
    "bytes"
)

print(
    "Normal attribute dictionary size:",
    sys.getsizeof(normal_student.__dict__),
    "bytes"
)

print(
    "Optimized object size:",
    sys.getsizeof(optimized_student),
    "bytes"
)
