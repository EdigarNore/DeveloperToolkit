from fastapi import FastAPI, HTTPException

app = FastAPI()

# Simulated database
productions = {
    1: {
        "name": "The Last Kingdom",
        "type": "Movie",
        "status": "Active"
    },
    2: {
        "name": "City Lights",
        "type": "Series",
        "status": "Completed"
    }
}


@app.get("/productions/{production_id}")
def get_production(
    production_id: int,
    include_status: bool = True
):

    production = productions.get(production_id)

    if production is None:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    result = {
        "id": production_id,
        "name": production["name"],
        "type": production["type"]
    }

    if include_status:
        result["status"] = production["status"]

    return result
