from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import (
    create_engine,
    String,
    Integer,
    DateTime,
    ForeignKey,
    select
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
    actor_id: Mapped[int] = mapped_column(ForeignKey("actors.id"))
    role_id: Mapped[int] = mapped_column(ForeignKey("casting_roles.id"))
    file_name: Mapped[str] = mapped_column(String(255))
    file_path: Mapped[str] = mapped_column(String(500))
    file_size: Mapped[int] = mapped_column(Integer)
    uploaded_at: Mapped[datetime] = mapped_column(DateTime)


Base.metadata.create_all(bind=engine)


class AuditionResponse(BaseModel):
    audition_id: int
    actor_id: int
    actor_name: str
    role_id: int
    file_name: str
    file_size_bytes: int
    uploaded_at: datetime


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.get(
    "/roles/{role_id}/auditions",
    response_model=list[AuditionResponse]
)
def list_role_auditions(
    role_id: int,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    statement = (
        select(AuditionVideo, Actor)
        .join(Actor, AuditionVideo.actor_id == Actor.id)
        .where(AuditionVideo.role_id == role_id)
        .order_by(AuditionVideo.uploaded_at.desc())
    )

    results = database.execute(statement).all()

    auditions = []

    for audition, actor in results:

        auditions.append(
            AuditionResponse(
                audition_id=audition.id,
                actor_id=actor.id,
                actor_name=actor.name,
                role_id=role.id,
                file_name=audition.file_name,
                file_size_bytes=audition.file_size,
                uploaded_at=audition.uploaded_at
            )
        )

    return auditions
