import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Read configuration values
app_name = os.getenv("APP_NAME", "My Python App")
app_environment = os.getenv("APP_ENV", "development")
api_key = os.getenv("API_KEY")

print("Application:", app_name)
print("Environment:", app_environment)

if api_key:
    print("API key is configured.")
else:
    print("API key is not configured.")
