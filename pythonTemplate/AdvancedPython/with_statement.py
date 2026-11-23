# Using a context manager to work with files

with open("example.txt", "w") as file:
    file.write("Learning Python context managers!")

print("File written successfully.")


# Read the file using another context manager

with open("example.txt", "r") as file:
    content = file.read()

print("File content:", content)
