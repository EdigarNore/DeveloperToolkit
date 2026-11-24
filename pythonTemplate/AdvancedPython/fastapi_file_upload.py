from pathlib import Path
from uuid import uuid4

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

app = FastAPI()

UPLOAD_FOLDER = Path("uploads/auditions")
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB

ALLOWED_CONTENT_TYPES = {
    "video/mp4",
    "video/webm",
    "video/quicktime"
}


@app.post("/auditions/upload")
async def upload_audition(
    video: UploadFile = File(...)
):

    if video.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only MP4, WebM and MOV videos are allowed."
        )

    extension = Path(video.filename or "").suffix.lower()

    allowed_extensions = {".mp4", ".webm", ".mov"}

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported video file extension."
        )

    file_name = f"{uuid4().hex}{extension}"
    file_path = UPLOAD_FOLDER / file_name

    total_size = 0

    try:
        with file_path.open("xb") as destination:

            while chunk := await video.read(1024 * 1024):

                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="Video exceeds the 100 MB limit."
                    )

                destination.write(chunk)

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except OSError:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Could not save audition video."
        )

    finally:
        await video.close()

    return {
        "message": "Audition video uploaded successfully.",
        "file_name": file_name,
        "file_size_bytes": total_size,
        "content_type": video.content_type
    }
