import subprocess
import sys

# Safe approach: pass commands as a list
result = subprocess.run(
    [
        sys.executable,
        "-c",
        "print('Command executed safely!')"
    ],
    capture_output=True,
    text=True,
    check=True
)

print(result.stdout)


# Demonstrate why shell=True requires caution
user_input = "example; echo This is another command"

print("User input received:", user_input)

# Avoid passing untrusted input into shell commands.
# Prefer argument lists and shell=False (the default).
