import asyncio
import json
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI()

UPLOAD_FOLDER = Path("uploads/auditions")

MIN_DURATION_SECONDS = 180  # 3 minutes


async def get_video_duration(video_path: Path) -> float:
    """
    Inspect a video using ffprobe and return its duration.
    """

    process = await asyncio.create_subprocess_exec(
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        str(video_path),
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )

    stdout, stderr = await process.communicate()

    if process.returncode != 0:
        raise ValueError("Could not inspect video metadata.")

    metadata = json.loads(stdout.decode("utf-8"))

    duration = metadata.get("format", {}).get("duration")

    if duration is None:
        raise ValueError("Video duration information is missing.")

    return float(duration)


@app.get("/auditions/{file_name}/validate-duration")
async def validate_video_duration(file_name: str):

    # Prevent directory traversal through the filename.
    if Path(file_name).name != file_name:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename."
        )

    video_path = UPLOAD_FOLDER / file_name

    if not video_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Audition video not found."
        )

    try:
        duration = await get_video_duration(video_path)

    except (ValueError, json.JSONDecodeError):
        raise HTTPException(
            status_code=422,
            detail="Invalid or unsupported video file."
        )

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="FFprobe is not installed or is unavailable."
        )

    if duration < MIN_DURATION_SECONDS:
        raise HTTPException(
            status_code=422,
            detail="Audition video must be at least 3 minutes long."
        )

    return {
        "message": "Audition video duration is valid.",
        "duration_seconds": round(duration, 2),
        "minimum_duration_seconds": MIN_DURATION_SECONDS,
        "valid": True
    }
