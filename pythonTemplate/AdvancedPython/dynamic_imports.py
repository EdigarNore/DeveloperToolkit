import importlib


# Import a module dynamically
module_name = "math"

math_module = importlib.import_module(module_name)

# Use functions from the imported module
print("Square root of 144:", math_module.sqrt(144))

print("Value of pi:", math_module.pi)


# Dynamically import another module
random_module = importlib.import_module("random")

print("\nRandom number:", random_module.randint(1, 100))
