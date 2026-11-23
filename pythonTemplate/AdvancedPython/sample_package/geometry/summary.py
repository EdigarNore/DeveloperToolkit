# Import from modules in the same package
from .circle import calculate_circle_area
from .rectangle import calculate_rectangle_area


def compare_areas(radius, length, width):
    circle_area = calculate_circle_area(radius)
    rectangle_area = calculate_rectangle_area(length, width)

    print("Circle area:", round(circle_area, 2))
    print("Rectangle area:", rectangle_area)

    if circle_area > rectangle_area:
        print("The circle has a larger area.")
    elif rectangle_area > circle_area:
        print("The rectangle has a larger area.")
    else:
        print("Both shapes have equal areas.")
