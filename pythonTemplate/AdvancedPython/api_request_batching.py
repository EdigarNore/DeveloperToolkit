import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts_in_batches(batch_size=10):
    all_posts = []
    start = 0

    while True:
        try:
            response = requests.get(
                API_URL,
                params={
                    "_start": start,
                    "_limit": batch_size
                },
                timeout=10
            )

            response.raise_for_status()

            posts = response.json()

            if not posts:
                break

            all_posts.extend(posts)

            print(f"Retrieved {len(posts)} posts.")

            if len(posts) < batch_size:
                break

            start += batch_size

        except requests.exceptions.RequestException as error:
            print("Request failed:", error)
            return None

    return all_posts


def main():
    print("Fetching posts in batches...\n")

    posts = fetch_posts_in_batches(batch_size=10)

    if posts is None:
        return

    print("\nTotal posts retrieved:", len(posts))


if __name__ == "__main__":
    main()
