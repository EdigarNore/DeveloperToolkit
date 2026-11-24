from fastapi import FastAPI

app = FastAPI()

# Simulated casting applications
applications = [
    {"id": 1, "actor": "Edgar", "role": "Lead Actor"},
    {"id": 2, "actor": "Brian", "role": "Supporting Actor"},
    {"id": 3, "actor": "Mary", "role": "Lead Actress"},
    {"id": 4, "actor": "James", "role": "Supporting Actor"}
]


@app.get("/applications")
def get_applications(
    role: str | None = None,
    limit: int = 10
):
    results = applications

    # Filter applications by role
    if role:
        results = [
            application
            for application in results
            if application["role"].lower() == role.lower()
        ]

    # Limit the number of results
    return results[:limit]
