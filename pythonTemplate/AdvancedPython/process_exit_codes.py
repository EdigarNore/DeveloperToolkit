import subprocess
import sys

# Child process that succeeds
success_process = subprocess.run(
    [
        sys.executable,
        "-c",
        "print('Operation completed successfully.')"
    ]
)

print("Success exit code:", success_process.returncode)


# Child process that fails
failure_process = subprocess.run(
    [
        sys.executable,
        "-c",
        "import sys; sys.exit(1)"
    ]
)

print("Failure exit code:", failure_process.returncode)


# Interpret the results
if success_process.returncode == 0:
    print("The first process succeeded.")

if failure_process.returncode != 0:
    print("The second process failed.")
