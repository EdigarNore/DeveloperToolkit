import re

text = "Contact Edgar at edgar@example.com or call 0712345678."


# Find an email address
email = re.search(r"[\w.-]+@[\w.-]+\.\w+", text)

if email:
    print("Email found:", email.group())


# Find a phone number
phone = re.search(r"\b\d{10}\b", text)

if phone:
    print("Phone number found:", phone.group())


# Replace the email address with a placeholder
updated_text = re.sub(
    r"[\w.-]+@[\w.-]+\.\w+",
    "[EMAIL HIDDEN]",
    text
)

print("\nUpdated text:")
print(updated_text)


# Replace all digits with X
hidden_numbers = re.sub(r"\d", "X", text)

print("\nHidden numbers:")
print(hidden_numbers)
