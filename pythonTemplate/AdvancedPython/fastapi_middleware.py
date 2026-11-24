from fastapi import FastAPI, Request
import time

app = FastAPI()


# Middleware runs for every request
@app.middleware("http")
async def request_timer(request: Request, call_next):

    start_time = time.perf_counter()

    # Pass the request to the endpoint
    response = await call_next(request)

    # Calculate how long the request took
    duration = time.perf_counter() - start_time

    # Add processing time to the response headers
    response.headers["X-Process-Time"] = str(duration)

    print(
        f"{request.method} {request.url.path} "
        f"completed in {duration:.4f} seconds"
    )

    return response


@app.get("/")
def home():
    return {"message": "Welcome to TRG!"}


@app.get("/applications")
def get_applications():
    return {
        "applications": ["Application 1", "Application 2"]
    }
