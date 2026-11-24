from dataclasses import dataclass


@dataclass
class ApplicationRequest:
    actor_id: int
    role_id: int
    audition_video_url: str


def validate_application(data):
    errors = []

    if not isinstance(data, dict):
        return ["Request data must be an object."]

    actor_id = data.get("actor_id")
    role_id = data.get("role_id")
    video_url = data.get("audition_video_url")

    if not isinstance(actor_id, int) or isinstance(actor_id, bool) or actor_id <= 0:
        errors.append("Actor ID must be a positive integer.")

    if not isinstance(role_id, int) or isinstance(role_id, bool) or role_id <= 0:
        errors.append("Role ID must be a positive integer.")

    if not isinstance(video_url, str) or not video_url.strip():
        errors.append("Audition video URL is required.")

    return errors


def main():
    request_data = {
        "actor_id": 101,
        "role_id": 25,
        "audition_video_url": "https://example.com/audition.mp4"
    }

    errors = validate_application(request_data)

    if errors:
        print("Request rejected:")

        for error in errors:
            print("-", error)

        return

    application = ApplicationRequest(**request_data)

    print("Request accepted!")
    print(application)


if __name__ == "__main__":
    main()
