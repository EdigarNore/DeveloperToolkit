import ast


source_code = """
def greet(name):
    message = "Hello " + name
    print(message)

greet("Edgar")
"""


class CodeAnalyzer(ast.NodeVisitor):

    def visit_FunctionDef(self, node):
        print("Function found:", node.name)
        self.generic_visit(node)

    def visit_Name(self, node):
        print("Variable or name found:", node.id)
        self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            print("Function call found:", node.func.id)

        self.generic_visit(node)


tree = ast.parse(source_code)

analyzer = CodeAnalyzer()
analyzer.visit(tree)
