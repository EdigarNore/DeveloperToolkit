import argparse


# Create an argument parser
parser = argparse.ArgumentParser(
    description="DeveloperToolkit command-line example"
)

# Define command-line arguments
parser.add_argument(
    "--name",
    type=str,
    default="Guest",
    help="Enter your name"
)

parser.add_argument(
    "--age",
    type=int,
    required=True,
    help="Enter your age"
)

# Read the supplied arguments
args = parser.parse_args()

# Use the arguments
print("Hello,", args.name)
print("Your age is:", args.age)
