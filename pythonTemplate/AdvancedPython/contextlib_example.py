from contextlib import contextmanager


@contextmanager
def file_manager(filename, mode):

    print("Opening file...")

    file = open(filename, mode)

    try:
        yield file

    finally:
        print("Closing file...")
        file.close()


with file_manager("contextlib_example.txt", "w") as file:
    file.write("Learning Python contextlib!")

print("File operation completed.")
