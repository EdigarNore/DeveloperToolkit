from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()


# Simulated database
applications = {
    1: {"actor": "Edgar", "role": "Lead Actor"},
    2: {"actor": "Brian", "role": "Supporting Actor"}
}


# Reusable dependency
def get_application(application_id: int):

    application = applications.get(application_id)

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found."
        )

    return application


# First endpoint uses the dependency
@app.get("/applications/{application_id}")
def view_application(
    application: dict = Depends(get_application)
):
    return application


# Second endpoint reuses the same dependency
@app.get("/applications/{application_id}/actor")
def view_applicant(
    application: dict = Depends(get_application)
):
    return {
        "actor": application["actor"]
    }
