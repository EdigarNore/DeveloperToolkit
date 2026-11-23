# A generator produces values one at a time.

def number_generator():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50


# Create a generator object
numbers = number_generator()

# Retrieve values one at a time
print(next(numbers))
print(next(numbers))
print(next(numbers))

# Loop through the remaining values
for number in numbers:
    print(number)
