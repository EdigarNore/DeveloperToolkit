
import csv


def write_csv():
    students = [
        ["Name", "Age", "Marks"],
        ["Edgar", 21, 85],
        ["Brian", 23, 78],
        ["Mary", 20, 92]
    ]

    try:
        with open("students.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(students)

        print("CSV file created successfully!")

    except OSError as error:
        print("An error occurred:", error)


def read_csv():
    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.reader(file)

            print("\nStudent Records:")

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("CSV file does not exist.")

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    write_csv()
    read_csv()
