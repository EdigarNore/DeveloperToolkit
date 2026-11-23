import copy


# Original nested list
original = [
    [10, 20, 30],
    [40, 50, 60]
]


# Shallow copy
shallow_copy = copy.copy(original)

# Deep copy
deep_copy = copy.deepcopy(original)


# Modify an inner list
original[0][0] = 999

print("Original:", original)
print("Shallow copy:", shallow_copy)
print("Deep copy:", deep_copy)
