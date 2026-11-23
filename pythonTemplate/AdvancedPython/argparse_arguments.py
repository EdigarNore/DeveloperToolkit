import argparse


parser = argparse.ArgumentParser(
    description="Student information command-line tool"
)

# Positional arguments
parser.add_argument(
    "name",
    help="Student's name"
)

parser.add_argument(
    "course",
    help="Student's course"
)

# Optional arguments
parser.add_argument(
    "--age",
    type=int,
    default=18,
    help="Student's age"
)

parser.add_argument(
    "--level",
    type=int,
    default=1,
    help="Student's study level"
)

args = parser.parse_args()

print("STUDENT INFORMATION")
print("-------------------")
print("Name:", args.name)
print("Course:", args.course)
print("Age:", args.age)
print("Level:", args.level)
