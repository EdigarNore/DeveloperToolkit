import os


class Config:
    APP_NAME = os.getenv("APP_NAME", "My Python Application")
    DEBUG = os.getenv("APP_DEBUG", "False").lower() == "true"
    ENVIRONMENT = os.getenv("APP_ENV", "development")

    DATABASE_HOST = os.getenv("DB_HOST", "localhost")
    DATABASE_PORT = int(os.getenv("DB_PORT", "3306"))


def display_config():
    print("Application Configuration")
    print("--------------------------")

    print("Application:", Config.APP_NAME)
    print("Environment:", Config.ENVIRONMENT)
    print("Debug Mode:", Config.DEBUG)

    print("\nDatabase Configuration")
    print("----------------------")

    print("Host:", Config.DATABASE_HOST)
    print("Port:", Config.DATABASE_PORT)


if __name__ == "__main__":
    display_config()
