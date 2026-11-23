import multiprocessing
import os


def calculate_square(number):
    result = number * number

    print(
        f"Process ID: {os.getpid()} | "
        f"Number: {number} | "
        f"Square: {result}"
    )


if __name__ == "__main__":

    numbers = [2, 4, 6, 8, 10]

    processes = []

    for number in numbers:
        process = multiprocessing.Process(
            target=calculate_square,
            args=(number,)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("All processes completed.")
