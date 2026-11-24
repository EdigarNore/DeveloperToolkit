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
    uploaded_at: Mapped[DateTime] = mapped_column(DateTime)


Base.metadata.create_all(bind=engine)


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.get("/roles/{role_id}/auditions/search")
def search_auditions(
    role_id: int,
    actor_name: str | None = Query(default=None, min_length=1),
    min_file_size: int | None = Query(default=None, ge=0),
    max_file_size: int | None = Query(default=None, ge=0),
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

    if (
        min_file_size is not None
        and max_file_size is not None
        and min_file_size > max_file_size
    ):
        raise HTTPException(
            status_code=400,
            detail="Minimum file size cannot exceed maximum file size."
        )

    statement = (
        select(AuditionVideo, Actor)
        .join(Actor, AuditionVideo.actor_id == Actor.id)
        .where(AuditionVideo.role_id == role_id)
    )

    if actor_name:
        statement = statement.where(
            Actor.name.ilike(f"%{actor_name}%")
        )

    if min_file_size is not None:
        statement = statement.where(
            AuditionVideo.file_size >= min_file_size
        )

    if max_file_size is not None:
        statement = statement.where(
            AuditionVideo.file_size <= max_file_size
        )

    total_records = database.scalar(
        select(func.count())
        .select_from(statement.subquery())
    )

    offset = (page - 1) * page_size

    results = database.execute(
        statement
        .order_by(
            AuditionVideo.uploaded_at.desc(),
            AuditionVideo.id.desc()
        )
        .offset(offset)
        .limit(page_size)
    ).all()

    return {
        "role": role.title,
        "total_matching_records": total_records,
        "page": page,
        "page_size": page_size,
        "results": [
            {
                "audition_id": audition.id,
                "actor_id": actor.id,
                "actor_name": actor.name,
                "file_name": audition.file_name,
                "file_size_bytes": audition.file_size
            }
            for audition, actor in results
        ]
    }
