
class Calculator:

    def add(self, number1, number2, number3=0):
        return number1 + number2 + number3


calculator = Calculator()

# Adding two numbers
result1 = calculator.add(10, 20)

# Adding three numbers
result2 = calculator.add(10, 20, 30)

print("Two numbers:", result1)
print("Three numbers:", result2)
