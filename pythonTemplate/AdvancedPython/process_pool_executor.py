from concurrent.futures import ProcessPoolExecutor
import os


def calculate_square(number):
    result = number * number

    return (
        f"Process {os.getpid()}: "
        f"{number} squared = {result}"
    )


def main():

    numbers = [2, 4, 6, 8, 10, 12, 14, 16]

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = executor.map(calculate_square, numbers)

        for result in results:
            print(result)

    print("All calculations completed.")


if __name__ == "__main__":
    main()
