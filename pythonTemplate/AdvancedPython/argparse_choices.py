import argparse


parser = argparse.ArgumentParser(
    description="Application environment selector"
)

parser.add_argument(
    "--environment",
    choices=["development", "testing", "production"],
    default="development",
    help="Select the application environment"
)

parser.add_argument(
    "--port",
    type=int,
    choices=[3000, 5000, 8000, 8080],
    default=5000,
    help="Select an allowed server port"
)

args = parser.parse_args()

print("Application configuration")
print("-------------------------")
print("Environment:", args.environment)
print("Port:", args.port)
