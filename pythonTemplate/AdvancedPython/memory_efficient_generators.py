import sys


# Create a list containing one million numbers
numbers_list = [number for number in range(1_000_000)]


# Create a generator containing the same sequence
numbers_generator = (
    number for number in range(1_000_000)
)


# Compare memory sizes
print(
    "List memory:",
    sys.getsizeof(numbers_list),
    "bytes"
)

print(
    "Generator memory:",
    sys.getsizeof(numbers_generator),
    "bytes"
)


# Retrieve values one at a time
print("First generator value:", next(numbers_generator))
print("Second generator value:", next(numbers_generator))
print("Third generator value:", next(numbers_generator))
