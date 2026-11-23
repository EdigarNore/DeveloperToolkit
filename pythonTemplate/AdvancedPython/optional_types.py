def find_student(student_id: int) -> str | None:

    students = {
        1: "Edgar",
        2: "Brian",
        3: "David"
    }

    return students.get(student_id)


# Student exists
student = find_student(1)

if student is not None:
    print("Student found:", student)
else:
    print("Student not found.")


# Student does not exist
student = find_student(10)

if student is not None:
    print("Student found:", student)
else:
    print("Student not found.")
