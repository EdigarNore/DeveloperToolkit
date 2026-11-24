import subprocess
import sys
from pathlib import Path

# Define the output file
output_file = Path("process_output.txt")

# Run a child process and redirect its output
with output_file.open("w", encoding="utf-8") as file:
    subprocess.run(
        [
            sys.executable,
            "-c",
            "print('Hello from the child process!')"
        ],
        stdout=file,
        stderr=subprocess.STDOUT,
        check=True
    )

print("Process completed.")
print("Output saved to:", output_file.resolve())

# Read the saved output
print("\nFile contents:")

print(output_file.read_text(encoding="utf-8"))
