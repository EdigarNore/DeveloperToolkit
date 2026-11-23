import unittest


def add_numbers(a, b):
    return a + b


def multiply_numbers(a, b):
    return a * b


class TestMathOperations(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add_numbers(5, 3), 8)

    def test_multiplication(self):
        self.assertEqual(multiply_numbers(4, 3), 12)

    def test_negative_numbers(self):
        self.assertEqual(add_numbers(-5, 3), -2)


if __name__ == "__main__":
    unittest.main()
