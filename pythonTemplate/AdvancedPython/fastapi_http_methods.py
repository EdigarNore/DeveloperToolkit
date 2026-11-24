from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Production(BaseModel):
    name: str
    production_type: str


# Simulated database
productions = {
    1: {
        "name": "The Last Kingdom",
        "production_type": "Movie"
    }
}


# GET - Retrieve productions
@app.get("/productions")
def get_productions():
    return productions


# POST - Create a production
@app.post("/productions", status_code=201)
def create_production(production: Production):

    new_id = max(productions.keys(), default=0) + 1

    productions[new_id] = production.model_dump()

    return {
        "message": "Production created successfully.",
        "id": new_id
    }


# PUT - Replace an existing production
@app.put("/productions/{production_id}")
def update_production(
    production_id: int,
    production: Production
):

    if production_id not in productions:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    productions[production_id] = production.model_dump()

    return {
        "message": "Production updated successfully."
    }


# DELETE - Remove a production
@app.delete("/productions/{production_id}")
def delete_production(production_id: int):

    if production_id not in productions:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    del productions[production_id]

    return {
        "message": "Production deleted successfully."
    }
