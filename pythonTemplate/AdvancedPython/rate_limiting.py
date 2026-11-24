import time
from collections import defaultdict


class RateLimiter:
    def __init__(self, max_attempts=5, time_window=60):
        self.max_attempts = max_attempts
        self.time_window = time_window
        self.requests = defaultdict(list)

    def allow_request(self, user_id):
        current_time = time.time()

        # Keep only attempts within the time window.
        recent_requests = [
            timestamp
            for timestamp in self.requests[user_id]
            if current_time - timestamp < self.time_window
        ]

        self.requests[user_id] = recent_requests

        if len(recent_requests) >= self.max_attempts:
            return False

        self.requests[user_id].append(current_time)
        return True


def main():
    limiter = RateLimiter(max_attempts=5, time_window=60)

    user = "user_123"

    for attempt in range(7):
        if limiter.allow_request(user):
            print(f"Attempt {attempt + 1}: Request allowed")
        else:
            print(f"Attempt {attempt + 1}: Request blocked")


if __name__ == "__main__":
    main()
