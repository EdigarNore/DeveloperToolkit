from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Production(BaseModel):
    name: str
    production_type: str
    status: str


# Model for partial updates
class ProductionUpdate(BaseModel):
    name: str | None = None
    production_type: str | None = None
    status: str | None = None


# Simulated database
productions = {
    1: {
        "name": "The Last Kingdom",
        "production_type": "Movie",
        "status": "Active"
    }
}


@app.patch("/productions/{production_id}")
def update_production(
    production_id: int,
    updates: ProductionUpdate
):

    if production_id not in productions:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    # Extract only fields supplied by the client
    update_data = updates.model_dump(exclude_unset=True)

    # Apply the changes
    productions[production_id].update(update_data)

    return {
        "message": "Production updated successfully.",
        "production": productions[production_id]
    }
