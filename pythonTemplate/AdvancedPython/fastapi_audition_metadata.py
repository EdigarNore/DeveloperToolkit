from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from sqlalchemy import (
    create_engine,
    String,
    Integer,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_auditions.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Actor(Base):
    __tablename__ = "actors"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))


class CastingRole(Base):
    __tablename__ = "casting_roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100))


class AuditionVideo(Base):
    __tablename__ = "audition_videos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(
        ForeignKey("actors.id")
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("casting_roles.id")
    )

    file_name: Mapped[str] = mapped_column(String(255))
    file_path: Mapped[str] = mapped_column(String(500))
    file_size: Mapped[int] = mapped_column(Integer)

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


Base.metadata.create_all(bind=engine)


UPLOAD_FOLDER = Path("uploads/auditions")
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 100 * 1024 * 1024


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.post("/auditions/upload", status_code=201)
async def upload_audition(
    actor_id: int,
    role_id: int,
    video: UploadFile = File(...),
    database: Session = Depends(get_database)
):

    actor = database.get(Actor, actor_id)
    role = database.get(CastingRole, role_id)

    if actor is None or role is None:
        raise HTTPException(
            status_code=404,
            detail="Actor or casting role not found."
        )

    extension = Path(video.filename or "").suffix.lower()

    if extension not in {".mp4", ".mov", ".webm"}:
        raise HTTPException(
            status_code=400,
            detail="Unsupported video format."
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

        audition = AuditionVideo(
            actor_id=actor.id,
            role_id=role.id,
            file_name=file_name,
            file_path=str(file_path),
            file_size=total_size
        )

        database.add(audition)
        database.commit()
        database.refresh(audition)

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except Exception:
        database.rollback()
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Could not save audition video information."
        )

    finally:
        await video.close()

    return {
        "message": "Audition uploaded successfully.",
        "audition_id": audition.id,
        "actor": actor.name,
        "role": role.title,
        "file_name": audition.file_name,
        "file_size_bytes": audition.file_size,
        "uploaded_at": audition.uploaded_at.isoformat()
    }


@app.get("/auditions/{audition_id}")
def get_audition(
    audition_id: int,
    database: Session = Depends(get_database)
):

    audition = database.get(AuditionVideo, audition_id)

    if audition is None:
        raise HTTPException(
            status_code=404,
            detail="Audition not found."
        )

    return {
        "audition_id": audition.id,
        "actor_id": audition.actor_id,
        "role_id": audition.role_id,
        "file_name": audition.file_name,
        "file_size_bytes": audition.file_size,
        "uploaded_at": audition.uploaded_at.isoformat()
    }
