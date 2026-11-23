import multiprocessing
import os


def calculate_square(number):
    result = number * number

    return (
        f"Process {os.getpid()}: "
        f"{number} squared = {result}"
    )


if __name__ == "__main__":

    numbers = [2, 4, 6, 8, 10, 12, 14, 16]

    with multiprocessing.Pool(processes=4) as pool:

        results = pool.map(calculate_square, numbers)

    for result in results:
        print(result)

    print("All calculations completed.")
