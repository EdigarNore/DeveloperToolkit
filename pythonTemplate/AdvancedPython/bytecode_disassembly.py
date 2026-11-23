import dis


def calculate_total(price, quantity):
    total = price * quantity
    return total


# Execute the function
result = calculate_total(500, 3)

print("Total:", result)

# Display the function's bytecode
print("\nPython Bytecode:")

dis.dis(calculate_total)
