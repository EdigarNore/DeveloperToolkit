import subprocess
import sys
from pathlib import Path

# Get the current script's directory
current_directory = Path(__file__).resolve().parent

# Choose a different working directory
working_directory = current_directory / "sample_package"

# Run a child process inside that directory
result = subprocess.run(
    [
        sys.executable,
        "-c",
        "import os; print('Child process directory:', os.getcwd())"
    ],
    cwd=working_directory,
    capture_output=True,
    text=True,
    check=True
)

print(result.stdout)
