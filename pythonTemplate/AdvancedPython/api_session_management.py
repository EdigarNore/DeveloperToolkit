import requests


API_URL = "https://jsonplaceholder.typicode.com"


def fetch_posts(session):
    response = session.get(
        f"{API_URL}/posts",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


def fetch_users(session):
    response = session.get(
        f"{API_URL}/users",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


def main():
    try:
        # Create one reusable HTTP session.
        with requests.Session() as session:

            session.headers.update({
                "Accept": "application/json",
                "User-Agent": "DeveloperToolkit/1.0"
            })

            print("Fetching posts...")
            posts = fetch_posts(session)

            print("Posts retrieved:", len(posts))

            print("\nFetching users...")
            users = fetch_users(session)

            print("Users retrieved:", len(users))

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)


if __name__ == "__main__":
    main()
