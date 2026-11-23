class PositiveNumber:
    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__.get(self.name)

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError("Value must be positive.")

        instance.__dict__[self.name] = value


class Product:
    price = PositiveNumber()

    def __init__(self, price):
        self.price = price


product = Product(500)

print("Product price:", product.price)

product.price = 750
print("Updated price:", product.price)

# Uncomment to test validation:
# product.price = -100
