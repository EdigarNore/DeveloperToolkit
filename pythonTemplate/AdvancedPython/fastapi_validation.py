from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class CastingApplication(BaseModel):
    actor_name: str = Field(min_length=2, max_length=50)
    role_id: int = Field(gt=0)
    experience_years: int = Field(ge=0, le=60)


@app.post("/applications")
def create_application(application: CastingApplication):

    if application.experience_years > 30:
        raise HTTPException(
            status_code=400,
            detail="Please verify the experience information."
        )

    return {
        "message": "Application accepted.",
        "application": application
    }
