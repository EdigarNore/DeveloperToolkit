import secrets
import hashlib


def generate_token():
    # Generate a cryptographically secure random token.
    token = secrets.token_urlsafe(32)

    return token


def hash_token(token):
    # Store a hash instead of the original token.
    token_hash = hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()

    return token_hash


def verify_token(token, stored_hash):
    # Hash the submitted token and compare it.
    submitted_hash = hash_token(token)

    return secrets.compare_digest(
        submitted_hash,
        stored_hash
    )


def main():
    token = generate_token()

    stored_hash = hash_token(token)

    print("Generated token:", token)
    print("Stored token hash:", stored_hash)

    print("\nVerifying original token:")
    print(verify_token(token, stored_hash))

    print("\nVerifying incorrect token:")
    print(verify_token("incorrect-token", stored_hash))


if __name__ == "__main__":
    main()
