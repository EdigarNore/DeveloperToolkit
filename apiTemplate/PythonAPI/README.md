# Python API Client Template

A reusable Python template for communicating with REST APIs.

## Features

- API requests using the requests library
- Environment variable management
- Secure API key handling
- Basic error handling
- JSON response handling

## Requirements

Install the required libraries:

pip install -r requirements.txt

## Setup

1. Copy `.env.example` and rename the copy to `.env`.
2. Add your actual API key and base URL to `.env`.
3. Never upload your `.env` file to GitHub.

## Usage

Import the function:

from api_client import get_data

Call an API endpoint:

data = get_data("users")

print(data)
