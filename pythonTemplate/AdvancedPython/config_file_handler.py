import configparser
from pathlib import Path


config = configparser.ConfigParser()

config_file = Path("app_config.ini")

# Create default settings if the file doesn't exist
if not config_file.exists():
    config["APPLICATION"] = {
        "name": "DeveloperToolkit",
        "environment": "development",
        "debug": "true"
    }

    config["DATABASE"] = {
        "host": "localhost",
        "port": "3306",
        "database": "student_management"
    }

    with config_file.open("w") as file:
        config.write(file)

    print("Configuration file created.")

# Load settings from the file
config.read(config_file)

print("\nApplication settings:")
print("Name:", config["APPLICATION"]["name"])
print("Environment:", config["APPLICATION"]["environment"])
print("Debug:", config.getboolean("APPLICATION", "debug"))

print("\nDatabase settings:")
print("Host:", config["DATABASE"]["host"])
print("Port:", config.getint("DATABASE", "port"))
print("Database:", config["DATABASE"]["database"])
