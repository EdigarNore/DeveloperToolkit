from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()


# Simulated users
users = {
    "actor-token": {
        "username": "Edgar",
        "role": "actor"
    },
    "production-token": {
        "username": "Brian",
        "role": "production"
    },
    "director-token": {
        "username": "Mary",
        "role": "director"
    }
}


# Authentication dependency
def get_current_user(token: str):

    user = users.get(token)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication credentials."
        )

    return user


# Reusable role-checking dependency
def require_role(required_role: str):

    def check_role(current_user: dict = Depends(get_current_user)):

        if current_user["role"] != required_role:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to access this resource."
            )

        return current_user

    return check_role


# Actor-only endpoint
@app.get("/actor/dashboard")
def actor_dashboard(
    user: dict = Depends(require_role("actor"))
):
    return {
        "message": f"Welcome {user['username']}",
        "dashboard": "Actor Dashboard"
    }


# Production-only endpoint
@app.get("/production/dashboard")
def production_dashboard(
    user: dict = Depends(require_role("production"))
):
    return {
        "message": f"Welcome {user['username']}",
        "dashboard": "Production Dashboard"
    }


# Director-only endpoint
@app.get("/director/dashboard")
def director_dashboard(
    user: dict = Depends(require_role("director"))
):
    return {
        "message": f"Welcome {user['username']}",
        "dashboard": "Directors Dashboard"
    }
