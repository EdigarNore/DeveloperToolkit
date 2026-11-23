import sys
import math
import random


# Display imported modules
print("Total imported modules:", len(sys.modules))

# Check whether a module has been imported
if "math" in sys.modules:
    print("\nMath module is already loaded.")

# Retrieve a module from the module cache
math_module = sys.modules["math"]

print("Value of pi:", math_module.pi)


# Display some imported module names
print("\nRecently available module names:")

for module_name in list(sys.modules.keys())[-10:]:
    print(module_name)
