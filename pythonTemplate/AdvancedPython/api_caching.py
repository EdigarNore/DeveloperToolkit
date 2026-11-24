import time
from functools import wraps


def cache_with_expiry(expiry_seconds=10):
    def decorator(function):
        cache = {}

        @wraps(function)
        def wrapper(*args):
            current_time = time.time()

            if args in cache:
                result, timestamp = cache[args]

                if current_time - timestamp < expiry_seconds:
                    print("Returning cached result...")
                    return result

            print("Fetching fresh result...")
            result = function(*args)

            cache[args] = (result, current_time)

            return result

        return wrapper

    return decorator


@cache_with_expiry(expiry_seconds=10)
def get_user(user_id):
    # Simulate fetching user information from an API.
    time.sleep(2)

    return {
        "id": user_id,
        "name": "Edgar",
        "role": "Developer"
    }


def main():
    print(get_user(101))

    print("\nCalling again...")
    print(get_user(101))

    print("\nRequesting another user...")
    print(get_user(102))


if __name__ == "__main__":
    main()
