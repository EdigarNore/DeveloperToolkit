from fastapi import FastAPI, HTTPException, status

app = FastAPI()


@app.get("/applications")
def get_applications():

    applications = [
        {"id": 1, "actor": "Edgar"},
        {"id": 2, "actor": "Brian"}
    ]

    return applications


@app.post(
    "/applications",
    status_code=status.HTTP_201_CREATED
)
def create_application():

    return {
        "message": "Application created successfully."
    }


@app.get("/applications/{application_id}")
def get_application(application_id: int):

    if application_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid application ID."
        )

    if application_id > 2:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found."
        )

    return {
        "id": application_id,
        "actor": "Edgar"
    }


@app.delete(
    "/applications/{application_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_application(application_id: int):

    if application_id > 2 or application_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found."
        )

    # Demonstration only: no real database deletion.
    return None
