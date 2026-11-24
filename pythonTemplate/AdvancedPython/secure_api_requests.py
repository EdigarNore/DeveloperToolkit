import os
import requests


API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users():
    try:
        response = requests.get(
            API_URL,
            timeout=10
        )

        response.raise_for_status()

        users = response.json()

        return users

    except requests.exceptions.Timeout:
        print("The API request timed out.")

    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    except requests.exceptions.ConnectionError:
        print("Could not connect to the API.")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    return None


def main():
    users = fetch_users()

    if users is None:
        return

    for user in users:
        print("Name:", user.get("name"))
        print("Email:", user.get("email"))
        print("--------------------")


if __name__ == "__main__":
    main()
