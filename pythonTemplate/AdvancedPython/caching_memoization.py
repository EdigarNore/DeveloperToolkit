from functools import lru_cache
import time


# Cache previous Fibonacci calculations
@lru_cache(maxsize=None)
def fibonacci(number):

    if number < 2:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)


start_time = time.perf_counter()

result = fibonacci(35)

end_time = time.perf_counter()

print("Fibonacci result:", result)
print("Execution time:", end_time - start_time, "seconds")

# Display cache statistics
print("Cache information:", fibonacci.cache_info())
