import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def search_posts(user_id=None, title_keyword=None):
    try:
        params = {}

        if user_id is not None:
            params["userId"] = user_id

        if title_keyword:
            params["title_like"] = title_keyword

        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def main():
    print("Searching for posts...")

    posts = search_posts(user_id=1)

    if posts is None:
        return

    if not posts:
        print("No matching posts found.")
        return

    for post in posts:
        print("\nPost ID:", post["id"])
        print("Title:", post["title"])
        print("User ID:", post["userId"])


if __name__ == "__main__":
    main()
