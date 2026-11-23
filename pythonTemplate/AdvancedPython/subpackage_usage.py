from sample_package.geometry import (
    calculate_circle_area,
    calculate_rectangle_area
)

from sample_package.geometry.circle import (
    calculate_circle_circumference
)

from sample_package.geometry.rectangle import (
    calculate_rectangle_perimeter
)


# Circle calculations
radius = 7

print("CIRCLE")
print("Area:", calculate_circle_area(radius))
print("Circumference:", calculate_circle_circumference(radius))


# Rectangle calculations
length = 10
width = 5

print("\nRECTANGLE")
print("Area:", calculate_rectangle_area(length, width))
print("Perimeter:", calculate_rectangle_perimeter(length, width))
