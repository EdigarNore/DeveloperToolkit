import ast


source_code = """
def greet():
    print("Hello from Python")

greet()
"""


class FunctionRenamer(ast.NodeTransformer):

    def visit_FunctionDef(self, node):
        if node.name == "greet":
            node.name = "welcome"

        return self.generic_visit(node)


# Parse the original code
tree = ast.parse(source_code)

# Transform the function name
transformer = FunctionRenamer()
updated_tree = transformer.visit(tree)

# Fix missing AST location information
ast.fix_missing_locations(updated_tree)

# Display the modified source code
updated_code = ast.unparse(updated_tree)

print("Modified Python code:")
print(updated_code)
