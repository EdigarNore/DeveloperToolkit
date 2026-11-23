import subprocess
import sys


# Run a Python command as a separate process
result = subprocess.run(
    [
        sys.executable,
        "-c",
        "print('Hello from another Python process!')"
    ],
    capture_output=True,
    text=True,
    check=True
)

# Display the output
print("Command output:")
print(result.stdout)

# Display the exit code
print("Exit code:", result.returncode)
