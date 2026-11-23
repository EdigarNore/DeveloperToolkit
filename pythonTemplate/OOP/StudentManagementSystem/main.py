from student import Student
from student_manager import StudentManager
from grade_calculator import GradeCalculator


def main():
    manager = StudentManager()

    # Create students
    student1 = Student(1, "Edgar", 20)
    student2 = Student(2, "Brian", 21)

    # Register students
    manager.add_student(student1)
    manager.add_student(student2)

    # Add marks
    student1.add_mark(85)
    student1.add_mark(75)
    student1.add_mark(90)

    student2.add_mark(60)
    student2.add_mark(70)
    student2.add_mark(65)

    # Display all students
    manager.display_all_students()

    # Calculate and display grades
    print("\n--- Student Grades ---")

    for student in manager.students:
        average = student.calculate_average()

        print(f"{student.name}'s average: {average}")
        GradeCalculator.display_grade(average)


if __name__ == "__main__":
    main()
