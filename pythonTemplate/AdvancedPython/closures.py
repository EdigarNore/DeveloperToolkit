def outer_function(message):

    # This variable belongs to the outer function
    def inner_function():
        print(message)

    # Return the inner function
    return inner_function


# Create two closures
greeting = outer_function("Hello, welcome to Python!")
farewell = outer_function("Goodbye, see you again!")

# Call the returned functions
greeting()
farewell()
