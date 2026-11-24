import subprocess
import sys
import os
import signal
import time

# Start a child process that waits for a signal
process = subprocess.Popen(
    [
        sys.executable,
        "-c",
        """
import signal
import time
import sys

def handle_termination(signum, frame):
    print("Child process received termination signal!")
    sys.exit(0)

signal.signal(signal.SIGTERM, handle_termination)

print("Child process is running...", flush=True)

while True:
    time.sleep(1)
"""
    ],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

try:
    # Give the child process time to start
    time.sleep(1)

    print("Child process ID:", process.pid)

    # Send a termination signal
    print("Sending SIGTERM...")
    process.send_signal(signal.SIGTERM)

    # Wait for the child process to finish
    output, error = process.communicate(timeout=5)

    print("\nChild process output:")
    print(output)

    if error:
        print("Errors:", error)

    print("Exit code:", process.returncode)

except subprocess.TimeoutExpired:
    print("Child process did not stop. Forcing termination.")
    process.kill()
    process.communicate()
