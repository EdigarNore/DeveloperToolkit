import inspect


def calculate_total(price, quantity=1):
    """Calculate the total price."""
    return price * quantity


print("Function name:", calculate_total.__name__)

print("\nFunction documentation:")
print(inspect.getdoc(calculate_total))

print("\nFunction signature:")
print(inspect.signature(calculate_total))

print("\nFunction parameters:")
for name, parameter in inspect.signature(calculate_total).parameters.items():
    print(name, "-", parameter.kind)
