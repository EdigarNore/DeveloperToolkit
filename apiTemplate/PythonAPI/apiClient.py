import os
import requests
from dotenv import load_dotenv

# Load settings from the .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")
API_BASE_URL = os.getenv("API_BASE_URL")


def get_data(endpoint):
    if not API_KEY or not API_BASE_URL:
        raise ValueError("API_KEY or API_BASE_URL is missing")

    url = f"{API_BASE_URL}/{endpoint}"

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("API request failed:", error)
        return None
