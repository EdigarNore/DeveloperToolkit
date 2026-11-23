import subprocess
import sys


def run_with_timeout():
    try:
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "import time; time.sleep(10); print('Finished!')"
            ],
            capture_output=True,
            text=True,
            timeout=3
        )

        print("Output:", result.stdout)

    except subprocess.TimeoutExpired:
        print("ERROR: Command took too long.")
        print("Execution exceeded the 3-second limit.")


run_with_timeout()
