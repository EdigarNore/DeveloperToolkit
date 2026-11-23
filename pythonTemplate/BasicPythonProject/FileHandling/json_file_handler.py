
import json


def save_data():
    student = {
        "name": "Edgar",
        "age": 21,
        "course": "Computer Science",
        "marks": [75, 80, 90]
    }

    try:
        with open("student.json", "w") as file:
            json.dump(student, file, indent=4)

        print("JSON data saved successfully!")

    except OSError as error:
        print("An error occurred:", error)


def read_data():
    try:
        with open("student.json", "r") as file:
            student = json.load(file)

        print("\nStudent information:")
        print(student)

    except FileNotFoundError:
        print("JSON file does not exist.")

    except (OSError, json.JSONDecodeError) as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    save_data()
    read_data()
