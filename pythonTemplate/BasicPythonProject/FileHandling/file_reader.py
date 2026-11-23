
def read_file():
    try:
        with open("notes.txt", "r") as file:
            content = file.read()

        print("File contents:")
        print(content)

    except FileNotFoundError:
        print("The file does not exist.")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    read_file()
