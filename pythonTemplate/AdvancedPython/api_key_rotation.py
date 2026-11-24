import os
import secrets
import hashlib
import json
from pathlib import Path


KEY_FILE = Path("api_keys.json")


def generate_api_key():
    return secrets.token_urlsafe(32)


def hash_api_key(api_key):
    return hashlib.sha256(
        api_key.encode("utf-8")
    ).hexdigest()


def save_key_hash(api_key):
    key_hash = hash_api_key(api_key)

    data = {
        "active_key_hash": key_hash
    }

    KEY_FILE.write_text(
        json.dumps(data, indent=4),
        encoding="utf-8"
    )


def verify_api_key(api_key):
    if not KEY_FILE.exists():
        return False

    data = json.loads(
        KEY_FILE.read_text(encoding="utf-8")
    )

    stored_hash = data["active_key_hash"]

    return secrets.compare_digest(
        hash_api_key(api_key),
        stored_hash
    )


def main():
    # Generate a replacement API key.
    new_key = generate_api_key()

    # Store its hash rather than the original key.
    save_key_hash(new_key)

    print("New API key generated.")
    print("Keep this key somewhere secure:")
    print(new_key)

    print("\nTesting the new key:")
    print("Valid:", verify_api_key(new_key))


if __name__ == "__main__":
    main()
