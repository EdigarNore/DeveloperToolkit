import math


def calculate_circle_area(radius):
    if radius <= 0:
        raise ValueError("Radius must be positive.")

    return math.pi * radius ** 2


def calculate_circle_circumference(radius):
    if radius <= 0:
        raise ValueError("Radius must be positive.")

    return 2 * math.pi * radius
