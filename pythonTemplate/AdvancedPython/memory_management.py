import sys


# Create an object
numbers = [10, 20, 30, 40, 50]

# Check its memory reference count
print("Initial reference count:", sys.getrefcount(numbers))

# Create another reference to the same object
another_reference = numbers

print("After adding another reference:", sys.getrefcount(numbers))

# Remove the additional reference
del another_reference

print("After deleting the reference:", sys.getrefcount(numbers))


# Check the approximate memory size of the list
print("List memory size:", sys.getsizeof(numbers), "bytes")
