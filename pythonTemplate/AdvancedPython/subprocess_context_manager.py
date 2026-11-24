import subprocess
import sys

# Start a child process using a context manager
with subprocess.Popen(
    [
        sys.executable,
        "-c",
        "print('Hello from the child process!')"
    ],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
) as process:

    # Capture the process output
    output, error = process.communicate()

    print("Child process output:")
    print(output)

    if error:
        print("Errors:")
        print(error)

    print("Process ID:", process.pid)
    print("Exit code:", process.returncode)

print("Process resources have been cleaned up.")
