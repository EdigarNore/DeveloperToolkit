import os


# Read environment variables
username = os.getenv("APP_USERNAME", "Guest")
environment = os.getenv("APP_ENV", "development")
database_url = os.getenv("DATABASE_URL")

print("Application username:", username)
print("Application environment:", environment)

if database_url:
    print("Database configuration is available.")
else:
    print("Database configuration is not set.")


# Display whether a particular variable exists
if "APP_USERNAME" in os.environ:
    print("APP_USERNAME is configured.")
else:
    print("APP_USERNAME is not configured.")
