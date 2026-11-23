import configparser


# Create a configuration parser
config = configparser.ConfigParser()

# Define application settings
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

# Read configuration values
print("Application:", config["APPLICATION"]["name"])
print("Environment:", config["APPLICATION"]["environment"])

debug_mode = config.getboolean("APPLICATION", "debug")
print("Debug mode:", debug_mode)

print("\nDatabase settings:")
print("Host:", config["DATABASE"]["host"])
print("Port:", config.getint("DATABASE", "port"))
print("Database:", config["DATABASE"]["database"])
