from fastapi import FastAPI, APIRouter

app = FastAPI()

# Create separate routers
actor_router = APIRouter()
application_router = APIRouter()


# Actor endpoints
@actor_router.get("/actors")
def get_actors():
    return {
        "actors": ["Edgar", "Brian", "Mary"]
    }


@actor_router.get("/actors/{actor_id}")
def get_actor(actor_id: int):
    return {
        "actor_id": actor_id,
        "name": "Edgar"
    }


# Casting application endpoints
@application_router.get("/applications")
def get_applications():
    return {
        "applications": ["Application 1", "Application 2"]
    }


@application_router.post("/applications")
def create_application():
    return {
        "message": "Application submitted successfully."
    }


# Register routers with the main application
app.include_router(actor_router)
app.include_router(application_router)
