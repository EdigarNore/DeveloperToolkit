
import os


def check_file(filename):
    if os.path.exists(filename):
        print(f"{filename} exists.")

        if os.path.isfile(filename):
            print("It is a file.")
        else:
            print("It is not a regular file.")

    else:
        print(f"{filename} does not exist.")


if __name__ == "__main__":
    check_file("notes.txt")
