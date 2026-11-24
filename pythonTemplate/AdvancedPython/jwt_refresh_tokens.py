
import jwt
import datetime
import secrets
import os


SECRET_KEY = os.getenv("JWT_SECRET")

# Temporary storage for valid refresh tokens.
refresh_tokens = {}


def create_access_token(user_id):
    now = datetime.datetime.now(datetime.timezone.utc)

    payload = {
        "user_id": user_id,
        "exp": now + datetime.timedelta(minutes=15)
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )


def create_refresh_token(user_id):
    token = secrets.token_urlsafe(48)

    # Store the token and its associated user.
    refresh_tokens[token] = user_id

    return token


def refresh_access_token(refresh_token):
    user_id = refresh_tokens.get(refresh_token)

    if user_id is None:
        return None

    return create_access_token(user_id)


def main():
    if not SECRET_KEY:
        print("Set the JWT_SECRET environment variable first.")
        return

    user_id = 101

    # Initial login.
    access_token = create_access_token(user_id)
    refresh_token = create_refresh_token(user_id)

    print("Initial access token:")
    print(access_token)

    print("\nRefresh token:")
    print(refresh_token)

    # Obtain a new access token.
    new_access_token = refresh_access_token(refresh_token)

    if new_access_token:
        print("\nNew access token:")
        print(new_access_token)
    else:
        print("Refresh token is invalid.")


if __name__ == "__main__":
    main()
