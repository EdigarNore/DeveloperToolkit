import requests
from concurrent.futures import ThreadPoolExecutor, as_completed


BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_resource(resource):
    url = f"{BASE_URL}/{resource}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return resource, response.json()

    except requests.exceptions.RequestException as error:
        return resource, f"Request failed: {error}"


def main():
    resources = ["users", "posts", "comments", "albums"]

    print("Fetching API resources concurrently...\n")

    with ThreadPoolExecutor(max_workers=4) as executor:

        futures = [
            executor.submit(fetch_resource, resource)
            for resource in resources
        ]

        for future in as_completed(futures):
            resource, result = future.result()

            print(f"Resource: {resource}")

            if isinstance(result, list):
                print("Records retrieved:", len(result))
            else:
                print(result)

            print("------------------------")


if __name__ == "__main__":
    main()
