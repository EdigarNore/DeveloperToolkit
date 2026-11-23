# Import the custom module
import custom_module

# Use functions from the module
print(custom_module.greet("Edgar"))

total = custom_module.calculate_total(500, 3)
print("Total:", total)

average = custom_module.calculate_average([70, 80, 90])
print("Average:", average)

# Access module constants
print("\nModule information:")
print("Name:", custom_module.MODULE_NAME)
print("Version:", custom_module.VERSION)
