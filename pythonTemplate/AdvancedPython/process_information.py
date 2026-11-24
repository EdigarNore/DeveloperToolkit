import os
import sys
import platform
from pathlib import Path

# Get the current process ID
process_id = os.getpid()

# Get the parent process ID
parent_process_id = os.getppid()

# Get the Python executable location
python_executable = sys.executable

# Get the current working directory
working_directory = Path.cwd()

# Get the operating system
operating_system = platform.system()

# Display process information
print("PROCESS INFORMATION")
print("-------------------")

print("Process ID:", process_id)
print("Parent Process ID:", parent_process_id)
print("Python Executable:", python_executable)
print("Working Directory:", working_directory)
print("Operating System:", operating_system)
