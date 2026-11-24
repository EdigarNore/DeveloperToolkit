import requests
import time


API_URL = "https://jsonplaceholder.typicode.com"


def check_api_health():
    start_time = time.perf_counter()

    try:
        response = requests.get(
            API_URL,
            timeout=5
        )

        response.raise_for_status()

        response_time = time.perf_counter() - start_time

        return {
            "status": "healthy",
            "http_status": response.status_code,
            "response_time": round(response_time, 3)
        }

    except requests.exceptions.Timeout:
        return {
            "status": "unhealthy",
            "reason": "Request timed out"
        }

    except requests.exceptions.ConnectionError:
        return {
            "status": "unhealthy",
            "reason": "Connection failed"
        }

    except requests.exceptions.RequestException as error:
        return {
            "status": "unhealthy",
            "reason": str(error)
        }


def main():
    print("Checking API health...\n")

    result = check_api_health()

    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
