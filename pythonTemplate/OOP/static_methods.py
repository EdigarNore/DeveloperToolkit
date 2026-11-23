
class Calculator:

    @staticmethod
    def add(number1, number2):
        return number1 + number2

    @staticmethod
    def subtract(number1, number2):
        return number1 - number2

    @staticmethod
    def multiply(number1, number2):
        return number1 * number2


result1 = Calculator.add(20, 10)
result2 = Calculator.subtract(20, 10)
result3 = Calculator.multiply(20, 10)

print("Addition:", result1)
print("Subtraction:", result2)
print("Multiplication:", result3)
