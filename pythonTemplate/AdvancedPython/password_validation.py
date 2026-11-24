import re


def validate_password(password):
    """
    Check whether a password meets basic security requirements.
    """

    errors = []

    if len(password) < 8:
        errors.append("Password must contain at least 8 characters.")

    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain an uppercase letter.")

    if not re.search(r"[a-z]", password):
        errors.append("Password must contain a lowercase letter.")

    if not re.search(r"\d", password):
        errors.append("Password must contain a number.")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        errors.append("Password must contain a special character.")

    if errors:
        return False, errors

    return True, ["Password meets the basic requirements."]


def main():
    password = input("Enter your password: ")

    is_valid, messages = validate_password(password)

    if is_valid:
        print("\nPassword accepted!")
    else:
        print("\nPassword rejected.")

    for message in messages:
        print("-", message)


if __name__ == "__main__":
    main()
