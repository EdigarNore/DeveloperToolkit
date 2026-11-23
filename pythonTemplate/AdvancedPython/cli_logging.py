import logging
import argparse


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def register_student(name):
    if not name.strip():
        logger.error("Student name cannot be empty.")
        return

    logger.info("Starting student registration.")

    try:
        logger.info("Registering student: %s", name)
        logger.info("Student registered successfully.")

    except Exception:
        logger.exception("An unexpected error occurred.")


def main():
    parser = argparse.ArgumentParser(
        description="Student registration CLI"
    )

    parser.add_argument(
        "--name",
        required=True,
        help="Student name"
    )

    args = parser.parse_args()

    logger.info("Application started.")
    register_student(args.name)
    logger.info("Application finished.")


if __name__ == "__main__":
    main()
