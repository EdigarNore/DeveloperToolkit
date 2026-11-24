from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()

security = HTTPBearer()

# Demo token only. Real applications must verify tokens securely.
VALID_TOKEN = "demo-secret-token"


def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    if credentials.credentials != VALID_TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token."
        )

    return {
        "user_id": 1,
        "username": "Edgar"
    }


# Public endpoint: no authentication required
@app.get("/")
def home():
    return {"message": "Welcome to TRG!"}


# Protected endpoint: authentication required
@app.get("/profile")
def get_profile(
    current_user: dict = Depends(verify_token)
):
    return {
        "message": "Profile retrieved successfully.",
        "user": current_user
    }


# Another protected endpoint
@app.get("/dashboard")
def get_dashboard(
    current_user: dict = Depends(verify_token)
):
    return {
        "message": f"Welcome, {current_user['username']}!",
        "dashboard": "Your private dashboard"
    }
