import unittest


# Application function
def calculate_discount(price, discount_percentage):
    if price < 0:
        raise ValueError("Price cannot be negative.")

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100.")

    discount = price * (discount_percentage / 100)

    return price - discount


# Tests
class TestDiscountCalculator(unittest.TestCase):

    def test_normal_discount(self):
        self.assertEqual(calculate_discount(1000, 20), 800)

    def test_full_discount(self):
        self.assertEqual(calculate_discount(1000, 100), 0)

    def test_no_discount(self):
        self.assertEqual(calculate_discount(1000, 0), 1000)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_discount(-100, 20)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            calculate_discount(1000, 120)


if __name__ == "__main__":
    unittest.main()
