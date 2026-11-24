from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Define the structure of an application
class CastingApplication(BaseModel):
    actor_name: str
    role_id: int
    experience_years: int


# Accept application data from a client
@app.post("/applications")
def create_application(application: CastingApplication):

    return {
        "message": "Application received successfully!",
        "application": application
    }
