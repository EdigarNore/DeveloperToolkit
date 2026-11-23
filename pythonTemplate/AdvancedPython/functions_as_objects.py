def greet():
    print("Hello, welcome to Python!")


def goodbye():
    print("Goodbye! See you again.")


# Assign a function to another variable
message = greet

# Call the function through the new variable
message()


# Store functions in a list
functions = [greet, goodbye]

print("\nCalling functions from a list:")

for function in functions:
    function()
