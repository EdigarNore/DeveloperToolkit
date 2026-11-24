import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_page(page=1, limit=10):
    try:
        response = requests.get(
            API_URL,
            params={
                "_page": page,
                "_limit": limit
            },
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def main():
    page = 1
    limit = 10

    while True:
        print(f"\nFetching page {page}...")

        posts = fetch_page(page, limit)

        if posts is None:
            break

        if not posts:
            print("No more records available.")
            break

        for post in posts:
            print(f"Post ID: {post['id']}")
            print(f"Title: {post['title']}")
            print("----------------------")

        if len(posts) < limit:
            print("Reached the final page.")
            break

        page += 1


if __name__ == "__main__":
    main()
