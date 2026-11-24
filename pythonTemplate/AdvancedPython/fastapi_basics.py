from fastapi import FastAPI

# Create the API application
app = FastAPI(
    title="TRG Casting API",
    description="A beginner API built with FastAPI.",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to the TRG Casting API!"
    }


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Endpoint with a path parameter
@app.get("/applications/{application_id}")
def get_application(application_id: int):
    return {
        "application_id": application_id,
        "status": "Under review"
    }
