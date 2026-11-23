from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

print(Fore.GREEN + "SUCCESS: Student registered successfully!")

print(Fore.RED + "ERROR: Student ID already exists.")

print(Fore.YELLOW + "WARNING: Database connection is slow.")

print(Fore.CYAN + "INFO: Loading application...")

print(Style.BRIGHT + Fore.MAGENTA + "DeveloperToolkit")
