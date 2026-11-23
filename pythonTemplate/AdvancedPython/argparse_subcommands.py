import argparse


parser = argparse.ArgumentParser(
    description="Student management command-line tool"
)

subparsers = parser.add_subparsers(
    dest="command",
    required=True
)

# Add student command
add_parser = subparsers.add_parser(
    "add",
    help="Add a new student"
)

add_parser.add_argument(
    "name",
    help="Student's name"
)

# List students command
subparsers.add_parser(
    "list",
    help="Display all students"
)

# Delete student command
delete_parser = subparsers.add_parser(
    "delete",
    help="Delete a student"
)

delete_parser.add_argument(
    "student_id",
    type=int,
    help="Student ID"
)


args = parser.parse_args()

if args.command == "add":
    print(f"Adding student: {args.name}")

elif args.command == "list":
    print("Displaying all students...")

elif args.command == "delete":
    print(f"Deleting student ID: {args.student_id}")
