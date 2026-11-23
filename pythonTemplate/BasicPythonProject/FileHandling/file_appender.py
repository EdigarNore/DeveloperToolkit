
def append_file():
    try:
        with open("notes.txt", "a") as file:
            file.write("This line was added later.\n")

        print("Content appended successfully!")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    append_file()
