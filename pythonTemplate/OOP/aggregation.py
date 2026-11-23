
class Teacher:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, department_name, teacher):
        self.department_name = department_name
        self.teacher = teacher

    def display_details(self):
        print("Department:", self.department_name)
        print("Teacher:", self.teacher.name)


# Teacher exists independently
teacher1 = Teacher("Mr. James")

# Department receives an existing teacher object
department1 = Department("Computer Science", teacher1)

department1.display_details()
