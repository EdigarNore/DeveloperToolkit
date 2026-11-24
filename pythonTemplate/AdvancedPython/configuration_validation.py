import os


def load_configuration():
    config = {
        "APP_NAME": os.getenv("APP_NAME", "My Application"),
        "APP_ENV": os.getenv("APP_ENV", "development"),
        "DB_HOST": os.getenv("DB_HOST", "localhost"),
        "DB_PORT": os.getenv("DB_PORT", "3306"),
        "DEBUG": os.getenv("DEBUG", "false")
    }

    return config


def validate_configuration(config):
    errors = []

    if not config["APP_NAME"].strip():
        errors.append("Application name cannot be empty.")

    allowed_environments = ["development", "testing", "production"]

    if config["APP_ENV"] not in allowed_environments:
        errors.append("Invalid application environment.")

    try:
        port = int(config["DB_PORT"])

        if not 1 <= port <= 65535:
            errors.append("Database port must be between 1 and 65535.")

    except ValueError:
        errors.append("Database port must be a number.")

    if config["DEBUG"].lower() not in ["true", "false"]:
        errors.append("DEBUG must be true or false.")

    return errors


def main():
    config = load_configuration()
    errors = validate_configuration(config)

    if errors:
        print("Configuration errors found:")

        for error in errors:
            print("-", error)

        return

    print("Configuration is valid!")
    print("Application:", config["APP_NAME"])
    print("Environment:", config["APP_ENV"])


if __name__ == "__main__":
    main()
