import sys


def validate_age(age):
    if age < 0:
        print("ERROR: Age cannot be negative.")
        return False

    if age < 18:
        print("Access denied: You must be at least 18.")
        return False

    print("Access granted.")
    return True


def main():
    try:
        age = int(input("Enter your age: "))

    except ValueError:
        print("ERROR: Please enter a valid number.")
        sys.exit(1)

    if not validate_age(age):
        sys.exit(1)

    print("Program completed successfully.")
    sys.exit(0)


if __name__ == "__main__":
    main()
