import subprocess
import sys


command = [
    sys.executable,
    "-c",
    """
import sys

print("This is normal output.")
print("This is an error message.", file=sys.stderr)
"""
]

result = subprocess.run(
    command,
    capture_output=True,
    text=True
)

print("STANDARD OUTPUT (stdout):")
print(result.stdout)

print("STANDARD ERROR (stderr):")
print(result.stderr)

print("EXIT CODE:", result.returncode)
