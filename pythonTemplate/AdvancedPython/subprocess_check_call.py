import subprocess
import sys

try:
    # Execute a child process
    subprocess.check_call(
        [
            sys.executable,
            "-c",
            "print('Command executed successfully!')"
        ]
    )

    print("The command completed successfully.")

except subprocess.CalledProcessError as error:
    print("The command failed!")
    print("Exit code:", error.returncode)

print("Program finished.")
