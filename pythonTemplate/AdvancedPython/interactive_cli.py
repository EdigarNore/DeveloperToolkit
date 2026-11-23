def display_menu():
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("-------------------------")
    print("1. Register student")
    print("2. View students")
    print("3. Exit")


def register_student():
    name = input("Enter student name: ")
    course = input("Enter course: ")

    print("\nStudent registered successfully!")
    print("Name:", name)
    print("Course:", course)


def view_students():
    print("\nDisplaying student records...")


def main():
    while True:
        display_menu()

        choice = input("\nChoose an option: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            print("Exiting application...")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
