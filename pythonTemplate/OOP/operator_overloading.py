
class Money:

    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __str__(self):
        return f"KES {self.amount}"


money1 = Money(1500)
money2 = Money(2500)

total = money1 + money2

print("First Amount:", money1)
print("Second Amount:", money2)
print("Total Amount:", total)
