
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient funds!")

    def get_balance(self):
        return self.__balance


account = BankAccount("Edgar", 5000)

account.deposit(2000)
account.withdraw(1500)

print("Account Owner:", account.owner)
print("Current Balance:", account.get_balance())
