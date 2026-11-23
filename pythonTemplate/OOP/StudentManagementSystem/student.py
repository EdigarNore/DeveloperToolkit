from exceptions import InvalidMarkError


class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = []

    def add_mark(self, mark):
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise InvalidMarkError("Mark must be a number.")

        if not 0 <= mark <= 100:
            raise InvalidMarkError(
                "Mark must be between 0 and 100."
            )

        self.marks.append(mark)
        print(f"Mark {mark} added successfully.")

    def calculate_average(self):
        if not self.marks:
            return 0

        return sum(self.marks) / len(self.marks)

    def display_details(self):
        print("\n--- Student Details ---")
        print("ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("Average:", self.calculate_average())
