
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response, status

app = FastAPI()

UPLOAD_FOLDER = Path("uploads").resolve()


@app.delete("/auditions/{audition_id}")
def delete_audition(audition_id: int):
    """
    Delete an audition video from storage.

    A real application must verify the user's identity
    and permissions before allowing deletion.
    """

    filename = f"audition_{audition_id}.mp4"
    file_path = (UPLOAD_FOLDER / filename).resolve()

    # Prevent access outside the upload directory.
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

    try:
        file_path.unlink()

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Could not delete the audition video."
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
