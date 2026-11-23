import re

text = "Hellooo! I have 2 cats and 123 dogs."


# Match zero or more occurrences
print("Zero or more:", re.findall(r"o*", text))


# Match one or more digits
print("One or more digits:", re.findall(r"\d+", text))


# Match exactly three digits
print("Exactly three digits:", re.findall(r"\d{3}", text))


# Match two to four occurrences of 'o'
print("Two to four o's:", re.findall(r"o{2,4}", text))


# Match zero or one occurrence of 's'
print("Optional s:", re.findall(r"dog?s", text))
