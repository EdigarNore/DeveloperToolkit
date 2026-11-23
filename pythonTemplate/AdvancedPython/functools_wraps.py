from functools import wraps


def my_decorator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Executing function...")

        return function(*args, **kwargs)

    return wrapper


@my_decorator
def greet(name):
    """Greets a person by name."""
    print(f"Hello, {name}!")


greet("Edgar")

print("\nFunction information:")
print("Name:", greet.__name__)
print("Documentation:", greet.__doc__)
