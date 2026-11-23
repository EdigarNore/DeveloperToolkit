# A list comprehension stores all results in memory.
squares_list = [number ** 2 for number in range(1, 6)]

print("List comprehension:", squares_list)


# A generator expression produces values one at a time.
squares_generator = (number ** 2 for number in range(1, 6))

print("\nGenerator expression:")

for square in squares_generator:
    print(square)
