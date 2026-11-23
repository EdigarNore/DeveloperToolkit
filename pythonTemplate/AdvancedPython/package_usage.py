# Import selected functions from our package
from sample_package import add, subtract

# Import the calculator module directly
from sample_package import calculator

# Use imported functions
print("Addition:", add(20, 10))
print("Subtraction:", subtract(20, 10))

# Use other functions through the calculator module
print("Multiplication:", calculator.multiply(20, 10))
print("Division:", calculator.divide(20, 10))

# Display package information
from sample_package import PACKAGE_NAME, VERSION

print("\nPackage:", PACKAGE_NAME)
print("Version:", VERSION)
