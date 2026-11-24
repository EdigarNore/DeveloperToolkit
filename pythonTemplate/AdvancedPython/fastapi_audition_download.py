
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

app = FastAPI()

UPLOAD_FOLDER = Path("uploads").resolve()


@app.get("/auditions/{audition_id}/download")
def download_audition(audition_id: int):
    """
    Download an audition video.

    This is a learning example. In a real application,
    authenticate the user and verify their permissions
    before allowing access.
    """

    # Example filename based on the audition ID.
    filename = f"audition_{audition_id}.mp4"

    file_path = (UPLOAD_FOLDER / filename).resolve()

    # Prevent paths from escaping the upload directory.
    if UPLOAD_FOLDER not in file_path.parents:
        raise HTTPException(
            status_code=400,
            detail="Invalid file path."
        )

    # Check whether the video exists.
    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Audition video not found."
        )

    return FileResponse(
        path=file_path,
        media_type="video/mp4",
        filename=filename
    )
