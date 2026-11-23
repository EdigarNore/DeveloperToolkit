import re

text = "My name is Edgar and my age is 20."


# Capture a name and age separately
pattern = r"My name is (\w+) and my age is (\d+)"

result = re.search(pattern, text)

if result:
    print("Full match:", result.group(0))
    print("Name:", result.group(1))
    print("Age:", result.group(2))


# Named groups
pattern = r"My name is (?P<name>\w+) and my age is (?P<age>\d+)"

result = re.search(pattern, text)

if result:
    print("\nNamed groups:")
    print("Name:", result.group("name"))
    print("Age:", result.group("age"))
