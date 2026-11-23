from typing import TypeVar

T = TypeVar("T")


def get_first_item(items: list[T]) -> T:
    return items[0]


# List of integers
numbers = [10, 20, 30]
first_number = get_first_item(numbers)

print("First number:", first_number)


# List of strings
names = ["Edgar", "Brian", "David"]
first_name = get_first_item(names)

print("First name:", first_name)


# List of floating-point numbers
prices = [100.5, 250.75, 300.0]
first_price = get_first_item(prices)

print("First price:", first_price)
