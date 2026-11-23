source_code = """
def calculate_total(price, quantity):
    return price * quantity

result = calculate_total(500, 3)
print("Total:", result)
"""

# Compile source code into a code object
compiled_code = compile(
    source_code,
    filename="<example>",
    mode="exec"
)

print("Executing compiled Python code:")

# Execute the compiled code
exec(compiled_code)
