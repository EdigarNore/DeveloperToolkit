
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI()

UPLOAD_FOLDER = Path("uploads").resolve()
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB

ALLOWED_EXTENSIONS = {".mp4", ".mov"}


@app.put("/auditions/{audition_id}/video")
async def update_audition_video(
    audition_id: int,
    video: UploadFile = File(...)
):
    """
    Replace an existing audition video.

    A real application must authenticate the actor
    and confirm that they own this audition.
    """

    extension = Path(video.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only MP4 and MOV files are allowed."
        )

    file_path = (
        UPLOAD_FOLDER / f"audition_{audition_id}{extension}"
    ).resolve()

    if UPLOAD_FOLDER not in file_path.parents:
        raise HTTPException(
            status_code=400,
            detail="Invalid file path."
        )

    # Read the uploaded video with a size limit.
    content = await video.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Video exceeds the 100 MB limit."
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded video is empty."
        )

    # Save the replacement.
    try:
        file_path.write_bytes(content)

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Could not save the replacement video."
        )

    finally:
        await video.close()

    return {
        "message": "Audition video updated successfully.",
        "audition_id": audition_id,
        "filename": file_path.name
    }
