# Reusable functions inside a custom module

def greet(name):
    return f"Hello, {name}!"


def calculate_total(price, quantity):
    return price * quantity


def calculate_average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty list.")

    return sum(numbers) / len(numbers)


# Module information
MODULE_NAME = "Custom Python Module"
VERSION = "1.0"


if __name__ == "__main__":
    print(greet("Edgar"))
    print("Total:", calculate_total(500, 3))
    print("Average:", calculate_average([70, 80, 90]))
