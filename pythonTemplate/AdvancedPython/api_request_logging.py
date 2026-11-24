import logging
import time
import requests


API_URL = "https://jsonplaceholder.typicode.com/users"


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("api_requests.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def fetch_users():
    start_time = time.perf_counter()

    logger.info("Starting API request.")

    try:
        response = requests.get(
            API_URL,
            timeout=10
        )

        response.raise_for_status()

        users = response.json()

        duration = time.perf_counter() - start_time

        logger.info(
            "Request successful | Status: %s | Records: %s | Duration: %.3fs",
            response.status_code,
            len(users),
            duration
        )

        return users

    except requests.exceptions.RequestException as error:
        duration = time.perf_counter() - start_time

        logger.exception(
            "API request failed after %.3fs: %s",
            duration,
            error
        )

        return None


def main():
    users = fetch_users()

    if users is not None:
        print(f"\nRetrieved {len(users)} users.")


if __name__ == "__main__":
    main()
