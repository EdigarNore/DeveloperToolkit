import subprocess
import sys
import time


# Start a separate Python process
process = subprocess.Popen(
    [
        sys.executable,
        "-c",
        """
import time

for number in range(1, 6):
    print(f"Working... step {number}", flush=True)
    time.sleep(1)
"""
    ],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

print("Process started!")
print("Process ID:", process.pid)

# Monitor the process
while process.poll() is None:
    print("Process is still running...")
    time.sleep(0.5)

# Collect the output after completion
stdout, stderr = process.communicate()

print("\nProcess output:")
print(stdout)

if stderr:
    print("Process errors:")
    print(stderr)

print("Final exit code:", process.returncode)
