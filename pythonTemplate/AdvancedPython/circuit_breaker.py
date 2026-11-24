import time


class CircuitBreaker:
    def __init__(self, failure_threshold=3, recovery_timeout=5):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout

        self.failure_count = 0
        self.last_failure_time = None
        self.state = "CLOSED"

    def call(self, operation):
        # Check whether the circuit can attempt recovery.
        if self.state == "OPEN":
            elapsed = time.time() - self.last_failure_time

            if elapsed < self.recovery_timeout:
                print("Circuit is OPEN. Request blocked.")
                return None

            self.state = "HALF_OPEN"
            print("Circuit is HALF_OPEN. Testing service...")

        try:
            result = operation()

            # Successful operation resets the circuit.
            self.failure_count = 0
            self.state = "CLOSED"

            print("Operation successful.")
            return result

        except Exception as error:
            self.failure_count += 1
            self.last_failure_time = time.time()

            print("Operation failed:", error)

            if (
                self.failure_count >= self.failure_threshold
                or self.state == "HALF_OPEN"
            ):
                self.state = "OPEN"
                print("Circuit is now OPEN.")

            return None


def unreliable_service():
    raise ConnectionError("External service is unavailable.")


def main():
    breaker = CircuitBreaker(
        failure_threshold=3,
        recovery_timeout=5
    )

    for attempt in range(4):
        print(f"\nAttempt {attempt + 1}")
        breaker.call(unreliable_service)

    print("\nWaiting for recovery...")
    time.sleep(6)

    print("\nTesting service again:")
    breaker.call(lambda: "Service is working!")


if __name__ == "__main__":
    main()
