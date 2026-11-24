import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts():
    try:
        response = requests.get(
            API_URL,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def sort_posts(posts, sort_by="id", descending=False):
    if sort_by not in ["id", "title", "userId"]:
        raise ValueError("Unsupported sorting field.")

    return sorted(
        posts,
        key=lambda post: post[sort_by],
        reverse=descending
    )


def main():
    posts = fetch_posts()

    if posts is None:
        return

    # Sort posts by title alphabetically.
    sorted_posts = sort_posts(posts, sort_by="title")

    print("Posts sorted alphabetically by title:\n")

    for post in sorted_posts[:10]:
        print(f"ID: {post['id']}")
        print(f"Title: {post['title']}")
        print("--------------------")


if __name__ == "__main__":
    main()
