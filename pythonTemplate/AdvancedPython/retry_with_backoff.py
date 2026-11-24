import time
import random


def retry_operation(max_retries=5):
    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt + 1}...")

            # Simulate an operation that can fail.
            if random.random() < 0.7:
                raise ConnectionError("Temporary connection failure")

            print("Operation successful!")
            return True

        except ConnectionError as error:
            print("Error:", error)

            if attempt == max_retries - 1:
                print("Maximum retries reached.")
                return False

            # Exponential backoff with random jitter.
            delay = (2 ** attempt) + random.uniform(0, 1)

            print(f"Retrying in {delay:.2f} seconds...")
            time.sleep(delay)


if __name__ == "__main__":
    retry_operation()
