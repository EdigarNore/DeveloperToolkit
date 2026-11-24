import subprocess
import sys
import time


# Start a long-running process
process = subprocess.Popen(
    [
        sys.executable,
        "-c",
        "import time; time.sleep(30)"
    ]
)

print("Process started!")
print("Process ID:", process.pid)

# Give the process time to start
time.sleep(2)

# Terminate the process
print("Terminating process...")

process.terminate()

try:
    process.wait(timeout=5)
    print("Process terminated successfully.")

except subprocess.TimeoutExpired:
    print("Process did not stop. Forcing termination.")

    process.kill()
    process.wait()

print("Final exit code:", process.returncode)
