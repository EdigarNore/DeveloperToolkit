import timeit


# Method 1: Using a for loop
def using_loop():
    result = []

    for number in range(10000):
        result.append(number * 2)

    return result


# Method 2: Using list comprehension
def using_comprehension():
    return [number * 2 for number in range(10000)]


# Measure execution time
loop_time = timeit.timeit(
    using_loop,
    number=1000
)

comprehension_time = timeit.timeit(
    using_comprehension,
    number=1000
)


print("For loop time:", loop_time, "seconds")
print("List comprehension time:", comprehension_time, "seconds")


if loop_time > comprehension_time:
    print("List comprehension was faster in this measurement.")
else:
    print("For loop was faster in this measurement.")
