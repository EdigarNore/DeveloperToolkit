from datetime import datetime, timezone

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import (
    create_engine,
    String,
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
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

DATABASE_URL = "sqlite:///./trg_eligibility.db"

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
    role_type: Mapped[str] = mapped_column(String(30))
    status: Mapped[str] = mapped_column(String(20), default="OPEN")
    application_deadline: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class CastingApplication(Base):
    __tablename__ = "casting_applications"

    __table_args__ = (
        UniqueConstraint("actor_id", "role_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(ForeignKey("actors.id"))
    role_id: Mapped[int] = mapped_column(ForeignKey("casting_roles.id"))


Base.metadata.create_all(bind=engine)


ROLE_LIMITS = {
    "main": 100,
    "supporting": 50,
    "minor": 20
}


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


def validate_application(
    actor_id: int,
    role_id: int,
    database: Session
):

    actor = database.get(Actor, actor_id)
    role = database.get(CastingRole, role_id)

    if actor is None:
        raise HTTPException(
            status_code=404,
            detail="Actor not found."
        )

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    if role.status != "OPEN":
        raise HTTPException(
            status_code=409,
            detail="This casting role is not open."
        )

    deadline = role.application_deadline

    if deadline.tzinfo is None:
        deadline = deadline.replace(tzinfo=timezone.utc)

    if datetime.now(timezone.utc) >= deadline:
        raise HTTPException(
            status_code=409,
            detail="The application deadline has passed."
        )

    role_type = role.role_type.lower()

    if role_type not in ROLE_LIMITS:
        raise HTTPException(
            status_code=400,
            detail="Invalid casting role category."
        )

    applicant_count = database.scalar(
        select(func.count())
        .select_from(CastingApplication)
        .where(CastingApplication.role_id == role.id)
    )

    if applicant_count >= ROLE_LIMITS[role_type]:
        raise HTTPException(
            status_code=409,
            detail="This casting role has reached its applicant limit."
        )

    existing_application = database.scalar(
        select(CastingApplication).where(
            CastingApplication.actor_id == actor.id,
            CastingApplication.role_id == role.id
        )
    )

    if existing_application:
        raise HTTPException(
            status_code=409,
            detail="You have already applied for this role."
        )

    return actor, role


@app.post("/applications", status_code=201)
def submit_application(
    actor_id: int,
    role_id: int,
    database: Session = Depends(get_database)
):

    actor, role = validate_application(
        actor_id,
        role_id,
        database
    )

    application = CastingApplication(
        actor_id=actor.id,
        role_id=role.id
    )

    database.add(application)

    try:
        database.commit()
        database.refresh(application)

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not submit application."
        )

    return {
        "message": "Application submitted successfully.",
        "application_id": application.id,
        "actor": actor.name,
        "role": role.title
    }
