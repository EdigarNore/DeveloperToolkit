import re

text = "Edgar123 is learning Python in 2026."


# Match digits
digits = re.findall(r"\d", text)
print("Digits:", digits)


# Match letters and numbers
word_characters = re.findall(r"\w+", text)
print("Words:", word_characters)


# Match whitespace
spaces = re.findall(r"\s", text)
print("Number of spaces:", len(spaces))


# Match letters only
letters = re.findall(r"[a-zA-Z]+", text)
print("Letters:", letters)


# Match uppercase letters
uppercase = re.findall(r"[A-Z]", text)
print("Uppercase letters:", uppercase)
