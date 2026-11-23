
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposit successful!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient funds!")

    def display_balance(self):
        print("Account Owner:", self.owner)
        print("Current Balance:", self.balance)


account = BankAccount("Edgar", 5000)

account.display_balance()

print()

account.deposit(2000)
account.withdraw(1500)

print()

account.display_balance()
