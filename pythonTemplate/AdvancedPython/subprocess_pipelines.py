import subprocess
import sys


# First process produces text
first_process = subprocess.Popen(
    [
        sys.executable,
        "-c",
        "print('Python Java HTML CSS Python SQL Java')"
    ],
    stdout=subprocess.PIPE,
    text=True
)

# Second process receives the first process's output
second_process = subprocess.run(
    [
        sys.executable,
        "-c",
        """
import sys

text = sys.stdin.read()
words = text.split()

for word in words:
    if word == "Python":
        print(word)
"""
    ],
    stdin=first_process.stdout,
    capture_output=True,
    text=True
)

# Close the pipe after connecting the processes
first_process.stdout.close()

# Wait for the first process to finish
first_return_code = first_process.wait()

print("Filtered output:")
print(second_process.stdout)

print("First process exit code:", first_return_code)
print("Second process exit code:", second_process.returncode)
