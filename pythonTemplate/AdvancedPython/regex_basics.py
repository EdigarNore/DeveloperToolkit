import re

text = "Python is powerful. Python is popular."


# Search for a word
result = re.search("Python", text)

if result:
    print("Word found:", result.group())


# Find all occurrences
matches = re.findall("Python", text)

print("All matches:", matches)


# Replace text
new_text = re.sub("Python", "Java", text)

print("Updated text:", new_text)
