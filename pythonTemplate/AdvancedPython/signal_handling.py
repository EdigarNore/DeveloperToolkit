import signal
import time
import sys


def handle_signal(signum, frame):
    print("\nInterrupt signal received!")
    print("Signal number:", signum)
    print("Cleaning up before exiting...")

    sys.exit(0)


# Register a handler for Ctrl+C
signal.signal(signal.SIGINT, handle_signal)

print("Program is running...")
print("Press Ctrl+C to trigger the signal handler.")

try:
    while True:
        print("Working...")
        time.sleep(2)

except SystemExit:
    print("Program exited safely.")
