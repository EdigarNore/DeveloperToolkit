
import jwt
import datetime
import os


SECRET_KEY = os.getenv("JWT_SECRET")


def create_token(user_id, role):
    if not SECRET_KEY:
        raise RuntimeError("JWT_SECRET is not configured")

    payload = {
        "user_id": user_id,
        "role": role,
        "iat": datetime.datetime.now(datetime.timezone.utc),
        "exp": datetime.datetime.now(datetime.timezone.utc)
              + datetime.timedelta(minutes=15)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )

    return token


def verify_token(token):
    if not SECRET_KEY:
        raise RuntimeError("JWT_SECRET is not configured")

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        return payload

    except jwt.ExpiredSignatureError:
        print("Token has expired.")

    except jwt.InvalidTokenError:
        print("Invalid token.")

    return None


def main():
    # Create a token for a production representative.
    token = create_token(
        user_id=101,
        role="production_representative"
    )

    print("Generated JWT:")
    print(token)

    # Verify the token.
    decoded = verify_token(token)

    if decoded:
        print("\nAuthenticated user:")
        print("User ID:", decoded["user_id"])
        print("Role:", decoded["role"])


if __name__ == "__main__":
    main()
