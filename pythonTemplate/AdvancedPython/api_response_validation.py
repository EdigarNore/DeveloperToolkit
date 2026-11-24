def validate_user(user):
    """Check whether an API user record has the expected structure."""

    if not isinstance(user, dict):
        return False, "User data must be a dictionary."

    required_fields = ["id", "name", "email"]

    for field in required_fields:
        if field not in user:
            return False, f"Missing required field: {field}"

    if not isinstance(user["id"], int):
        return False, "User ID must be an integer."

    if not isinstance(user["name"], str):
        return False, "Name must be text."

    if not isinstance(user["email"], str):
        return False, "Email must be text."

    if not user["name"].strip():
        return False, "Name cannot be empty."

    if "@" not in user["email"]:
        return False, "Email address is invalid."

    return True, "User data is valid."


def main():
    api_response = {
        "id": 101,
        "name": "Edgar",
        "email": "edgar@example.com"
    }

    is_valid, message = validate_user(api_response)

    print(message)

    if is_valid:
        print("User:", api_response["name"])
        print("Email:", api_response["email"])


if __name__ == "__main__":
    main()
