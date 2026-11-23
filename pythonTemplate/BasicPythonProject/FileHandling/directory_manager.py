
import os


def manage_directory():
    folder_name = "student_records"

    try:
        if not os.path.exists(folder_name):
            os.mkdir(folder_name)
            print("Directory created successfully!")
        else:
            print("Directory already exists.")

        print("\nContents of current directory:")

        for item in os.listdir("."):
            print(item)

    except OSError as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    manage_directory()
