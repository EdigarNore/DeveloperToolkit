import requests
from requests.adapters import HTTPAdapter


API_URL = "https://jsonplaceholder.typicode.com"


def create_session():
    session = requests.Session()

    # Configure connection pooling.
    adapter = HTTPAdapter(
        pool_connections=5,
        pool_maxsize=10,
        max_retries=2
    )

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def fetch_resource(session, resource):
    try:
        response = session.get(
            f"{API_URL}/{resource}",
            timeout=(3, 10)
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print(f"{resource}: Request timed out.")

    except requests.exceptions.RequestException as error:
        print(f"{resource}: Request failed: {error}")

    return None


def main():
    with create_session() as session:

        for resource in ["users", "posts", "albums"]:

            print(f"\nFetching {resource}...")

            data = fetch_resource(session, resource)

            if data is not None:
                print("Records retrieved:", len(data))


if __name__ == "__main__":
    main()
