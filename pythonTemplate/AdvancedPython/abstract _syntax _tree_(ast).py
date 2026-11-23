import ast

source_code = """
def calculate_total(price, quantity):
    return price * quantity

result = calculate_total(500, 3)
"""

# Parse source code into an Abstract Syntax Tree
tree = ast.parse(source_code)

# Display the tree structure
print("Abstract Syntax Tree:")
print(ast.dump(tree, indent=4))

# Inspect top-level elements
print("\nTop-level elements:")

for node in tree.body:
    if isinstance(node, ast.FunctionDef):
        print("Function:", node.name)

    elif isinstance(node, ast.Assign):
        print("Variable assignment detected")
