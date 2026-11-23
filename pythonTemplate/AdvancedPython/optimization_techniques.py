import time


numbers_list = list(range(1_000_000))
numbers_set = set(numbers_list)

search_value = 999_999


# Search using a list
start_time = time.perf_counter()

result_list = search_value in numbers_list

list_time = time.perf_counter() - start_time


# Search using a set
start_time = time.perf_counter()

result_set = search_value in numbers_set

set_time = time.perf_counter() - start_time


print("Found in list:", result_list)
print("Found in set:", result_set)

print("List search time:", list_time)
print("Set search time:", set_time)
