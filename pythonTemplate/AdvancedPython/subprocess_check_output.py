import subprocess
import sys

# Execute a child Python process and capture its output
try:
    output = subprocess.check_output(
        [
            sys.executable,
            "-c",
            "print('Hello from check_output!')"
        ],
        text=True
    )

    print("Command output:")
    print(output)

except subprocess.CalledProcessError as error:
    print("Command failed!")
    print("Exit code:", error.returncode)

print("Program finished.")
