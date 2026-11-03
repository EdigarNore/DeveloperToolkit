import requests

def test_api():
    url = "https://jsonplaceholder.typicode.com/users/1"

    response = requests.get(url)

    if response.status_code == 200:
        user = response.json()
        print("Name:", user["name"])
        print("Email:", user["email"])
    else:
        print("Request failed:", response.status_code)


if __name__ == "__main__":
    test_api()
