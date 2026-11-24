from pathlib import Path
from uuid import uuid4

import asyncio

from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI()

UPLOAD_FOLDER = Path("uploads/validated_auditions")
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 100 * 1024 * 1024

# Basic file signatures for common video containers.
VIDEO_SIGNATURES = {
    ".mp4": [b"ftyp"],
    ".mov": [b"ftyp"],
    ".webm": [b"\x1a\x45\xdf\xa3"]
}


async def read_file_header(video: UploadFile) -> bytes:
    await video.seek(0)
    header = await video.read(16)
    await video.seek(0)

    return header


def validate_video_signature(
    filename: str,
    header: bytes
) -> bool:

    extension = Path(filename).suffix.lower()

    signatures = VIDEO_SIGNATURES.get(extension, [])

    if not signatures:
        return False

    if extension in [".mp4", ".mov"]:
        return len(header) >= 8 and header[4:8] in signatures

    return any(
        header.startswith(signature)
        for signature in signatures
    )


@app.post("/auditions/validate-upload")
async def validate_upload(
    video: UploadFile = File(...)
):

    filename = video.filename or ""
    extension = Path(filename).suffix.lower()

    if extension not in VIDEO_SIGNATURES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported video extension."
        )

    header = await read_file_header(video)

    if not validate_video_signature(filename, header):
        raise HTTPException(
            status_code=422,
            detail="The uploaded file does not match the expected video format."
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
            detail="Could not save the video."
        )

    finally:
        await video.close()

    return {
        "message": "Video passed basic file-signature validation.",
        "file_name": file_name,
        "file_size_bytes": total_size
    }
