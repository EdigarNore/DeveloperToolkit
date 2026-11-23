# Basic variable type hints

name: str = "Edgar"
age: int = 20
height: float = 1.75
is_student: bool = True


# Function type hints

def greet(name: str) -> str:
    return f"Hello, {name}!"


def calculate_average(total: float, count: int) -> float:
    return total / count


print(greet(name))

average = calculate_average(250.0, 5)
print("Average:", average)

print("Age:", age)
print("Height:", height)
print("Is student:", is_student)
