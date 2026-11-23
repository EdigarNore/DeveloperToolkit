def my_decorator(function):

    def wrapper(*args, **kwargs):
        print("Function is starting...")

        result = function(*args, **kwargs)

        print("Function has finished.")

        return result

    return wrapper


@my_decorator
def greet(name):
    print(f"Hello, {name}!")


@my_decorator
def add_numbers(a, b):
    return a + b


greet("Edgar")

result = add_numbers(10, 20)
print("Result:", result)
