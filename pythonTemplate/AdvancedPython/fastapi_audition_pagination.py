from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import (
    create_engine,
    String,
    Integer,
    DateTime,
    ForeignKey,
    select,
    func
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


class CastingRole(Base):
    __tablename__ = "casting_roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100))


class AuditionVideo(Base):
    __tablename__ = "audition_videos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(Integer)
    role_id: Mapped[int] = mapped_column(
        ForeignKey("casting_roles.id")
    )

    file_name: Mapped[str] = mapped_column(String(255))
    file_path: Mapped[str] = mapped_column(String(500))
    file_size: Mapped[int] = mapped_column(Integer)
    uploaded_at: Mapped[DateTime] = mapped_column(DateTime)


Base.metadata.create_all(bind=engine)


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.get("/roles/{role_id}/auditions")
def get_paginated_auditions(
    role_id: int,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=50),
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    total_records = database.scalar(
        select(func.count())
        .select_from(AuditionVideo)
        .where(AuditionVideo.role_id == role_id)
    )

    offset = (page - 1) * page_size

    statement = (
        select(AuditionVideo)
        .where(AuditionVideo.role_id == role_id)
        .order_by(
            AuditionVideo.uploaded_at.desc(),
            AuditionVideo.id.desc()
        )
        .offset(offset)
        .limit(page_size)
    )

    auditions = database.scalars(statement).all()

    total_pages = (
        (total_records + page_size - 1) // page_size
        if total_records else 0
    )

    return {
        "role": role.title,
        "pagination": {
            "current_page": page,
            "page_size": page_size,
            "total_records": total_records,
            "total_pages": total_pages,
            "has_next_page": page < total_pages,
            "has_previous_page": page > 1 and total_pages > 0
        },
        "auditions": [
            {
                "audition_id": audition.id,
                "actor_id": audition.actor_id,
                "file_name": audition.file_name,
                "file_size_bytes": audition.file_size,
                "uploaded_at": audition.uploaded_at
            }
            for audition in auditions
        ]
    }
