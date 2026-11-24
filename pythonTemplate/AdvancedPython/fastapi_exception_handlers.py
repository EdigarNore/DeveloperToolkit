from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


# Custom exception
class ApplicationNotFoundError(Exception):
    def __init__(self, application_id: int):
        self.application_id = application_id


# Global handler for our custom exception
@app.exception_handler(ApplicationNotFoundError)
async def application_not_found_handler(
    request: Request,
    exception: ApplicationNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Application not found.",
            "application_id": exception.application_id
        }
    )


# Simulated database
applications = {
    1: {"actor": "Edgar", "role": "Lead Actor"},
    2: {"actor": "Brian", "role": "Supporting Actor"}
}


@app.get("/applications/{application_id}")
def get_application(application_id: int):

    application = applications.get(application_id)

    if application is None:
        raise ApplicationNotFoundError(application_id)

    return application
