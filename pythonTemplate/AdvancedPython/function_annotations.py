def calculate_total(price: float, quantity: int) -> float:
    return price * quantity


def format_name(first_name: str, last_name: str) -> str:
    return f"{first_name} {last_name}"


# Access function annotations
print("Calculate total annotations:")
print(calculate_total.__annotations__)

print("\nFormat name annotations:")
print(format_name.__annotations__)


# Call the functions
total = calculate_total(250.50, 3)
name = format_name("Edgar", "Nore")

print("\nTotal:", total)
print("Full name:", name)
