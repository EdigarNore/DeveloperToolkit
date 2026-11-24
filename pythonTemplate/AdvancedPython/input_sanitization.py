import html
import re


def sanitize_text(user_input):
    # Remove leading and trailing whitespace.
    cleaned = user_input.strip()

    # Remove unwanted control characters.
    cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", cleaned)

    # Escape HTML special characters.
    safe_text = html.escape(cleaned)

    return safe_text


def main():
    user_input = input("Enter some text: ")

    safe_input = sanitize_text(user_input)

    print("\nOriginal input:")
    print(user_input)

    print("\nSanitized input:")
    print(safe_input)


if __name__ == "__main__":
    main()
