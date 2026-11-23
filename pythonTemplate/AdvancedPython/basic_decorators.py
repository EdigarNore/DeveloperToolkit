def my_decorator(function):

    def wrapper():
        print("Before the function executes.")

        function()

        print("After the function executes.")

    return wrapper


@my_decorator
def greet():
    print("Hello! Welcome to Python decorators.")


greet()
