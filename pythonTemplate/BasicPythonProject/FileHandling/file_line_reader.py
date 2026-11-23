
def read_lines():
    try:
        with open("notes.txt", "r") as file:
            for line_number, line in enumerate(file, start=1):
                print(f"Line {line_number}: {line.strip()}")

    except FileNotFoundError:
        print("The file does not exist.")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    read_lines()
