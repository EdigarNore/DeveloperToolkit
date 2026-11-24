
import hashlib
import secrets
import hmac


def hash_password(password):
    # Generate a unique random salt.
    salt = secrets.token_bytes(16)

    # Derive a secure password hash.
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600_000
    )

    # Store both salt and hash.
    return salt.hex(), password_hash.hex()


def verify_password(password, salt_hex, stored_hash):
    salt = bytes.fromhex(salt_hex)

    # Hash the supplied password using the original salt.
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600_000
    ).hex()

    # Compare hashes safely.
    return hmac.compare_digest(new_hash, stored_hash)


def main():
    password = "MySecurePassword123!"

    salt, stored_hash = hash_password(password)

    print("Stored salt:", salt)
    print("Stored password hash:", stored_hash)

    print("\nCorrect password:",
          verify_password(password, salt, stored_hash))

    print("Incorrect password:",
          verify_password("WrongPassword", salt, stored_hash))


if __name__ == "__main__":
    main()
