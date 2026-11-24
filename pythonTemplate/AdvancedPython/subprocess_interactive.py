import subprocess
import sys

# Create a child process that asks for user input
process = subprocess.Popen(
    [
        sys.executable,
        "-c",
        """
name = input("Enter your name: ")
print(f"Hello, {name}! Welcome to Python subprocesses.")
"""
    ],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send input to the child process
output, error = process.communicate(
    input="Edgar\n"
)

# Display the child's output
print("Child process response:")
print(output)

# Display errors if any occurred
if error:
    print("Errors:")
    print(error)

print("Exit code:", process.returncode)
