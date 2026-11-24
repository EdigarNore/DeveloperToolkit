import hmac
import hashlib
import json
import os


def generate_signature(payload, secret):
    signature = hmac.new(
        secret.encode("utf-8"),
        payload,
        hashlib.sha256
    ).hexdigest()

    return signature


def verify_signature(payload, received_signature, secret):
    expected_signature = generate_signature(
        payload,
        secret
    )

    return hmac.compare_digest(
        expected_signature,
        received_signature
    )


def main():
    secret = os.getenv("WEBHOOK_SECRET")

    if not secret:
        print("WEBHOOK_SECRET environment variable is missing.")
        return

    # Simulated webhook payload.
    event = {
        "event": "payment.successful",
        "payment_id": "PAY12345",
        "amount": 500
    }

    payload = json.dumps(
        event,
        separators=(",", ":")
    ).encode("utf-8")

    # Simulate the signature supplied by the sender.
    received_signature = generate_signature(
        payload,
        secret
    )

    is_valid = verify_signature(
        payload,
        received_signature,
        secret
    )

    if is_valid:
        print("Webhook signature verified!")
        print("Event:", event["event"])
    else:
        print("Invalid webhook signature. Request rejected.")


if __name__ == "__main__":
    main()
