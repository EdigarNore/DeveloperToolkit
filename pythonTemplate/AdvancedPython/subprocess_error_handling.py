import subprocess
import sys


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )

        print("Command executed successfully.")
        print("Output:", result.stdout)

    except subprocess.CalledProcessError as error:
        print("Command failed.")
        print("Exit code:", error.returncode)
        print("Error:", error.stderr)

    except FileNotFoundError:
        print("ERROR: Command or program was not found.")


# Successful command
print("SUCCESSFUL COMMAND:")
run_command([
    sys.executable,
    "-c",
    "print('Hello from Python!')"
])


# Failed command
print("\nFAILED COMMAND:")
run_command([
    sys.executable,
    "-c",
    "raise SystemExit(1)"
])
