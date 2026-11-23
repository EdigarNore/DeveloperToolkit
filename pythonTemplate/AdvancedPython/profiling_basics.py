import cProfile


def calculate_squares():
    numbers = []

    for number in range(1, 100000):
        numbers.append(number ** 2)

    return numbers


def calculate_cubes():
    numbers = []

    for number in range(1, 100000):
        numbers.append(number ** 3)

    return numbers


def main():
    calculate_squares()
    calculate_cubes()


# Profile the application
if __name__ == "__main__":
    profiler = cProfile.Profile()

    profiler.enable()

    main()

    profiler.disable()

    profiler.print_stats(sort="cumtime")
