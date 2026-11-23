
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


class Manager(Employee):

    def manage_team(self):
        print(self.name, "is managing a team.")


class Developer(Employee):

    def write_code(self):
        print(self.name, "is writing code.")


manager = Manager("Edgar", 80000)
developer = Developer("Brian", 65000)

manager.display_details()
manager.manage_team()

print()

developer.display_details()
developer.write_code()
