# A list is an iterable object
numbers = [10, 20, 30, 40, 50]

# Convert the iterable into an iterator
number_iterator = iter(numbers)

# Retrieve values one at a time
print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))
print(next(number_iterator))
