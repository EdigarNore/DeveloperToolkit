import subprocess
import sys
import os

# Copy the current environment variables
environment = os.environ.copy()

# Add a custom environment variable
environment["APP_MODE"] = "development"

# Run a child Python process
result = subprocess.run(
    [
        sys.executable,
        "-c",
        "import os; print('Application mode:', os.getenv('APP_MODE'))"
    ],
    env=environment,
    capture_output=True,
    text=True
)

print(result.stdout)
