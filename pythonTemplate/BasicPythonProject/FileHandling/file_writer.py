
def write_file():
    try:
        with open("notes.txt", "w") as file:
            file.write("Welcome to Python File Handling!\n")
            file.write("This is my first file handling template.\n")

        print("File written successfully!")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    write_file()
