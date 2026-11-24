from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import (
    create_engine,
    ForeignKey,
    String,
    Integer,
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
from sqlalchemy.exc import IntegrityError

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_applicant_limits.db"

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


class CastingApplication(Base):
    __tablename__ = "casting_applications"

    __table_args__ = (
        UniqueConstraint("actor_id", "role_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(ForeignKey("actors.id"))
    role_id: Mapped[int] = mapped_column(ForeignKey("casting_roles.id"))


Base.metadata.create_all(bind=engine)


class ApplicationCreate(BaseModel):
    actor_id: int
    role_id: int


# Applicant caps for each role category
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


@app.post("/applications", status_code=201)
def create_application(
    data: ApplicationCreate,
    database: Session = Depends(get_database)
):

    actor = database.get(Actor, data.actor_id)
    role = database.get(CastingRole, data.role_id)

    if actor is None or role is None:
        raise HTTPException(
            status_code=404,
            detail="Actor or casting role not found."
        )

    role_type = role.role_type.lower()

    if role_type not in ROLE_LIMITS:
        raise HTTPException(
            status_code=400,
            detail="Invalid casting role category."
        )

    # Count existing applications
    applicant_count = database.scalar(
        select(func.count())
        .select_from(CastingApplication)
        .where(CastingApplication.role_id == role.id)
    )

    applicant_limit = ROLE_LIMITS[role_type]

    if applicant_count >= applicant_limit:
        raise HTTPException(
            status_code=409,
            detail="Applications Closed. This role has reached its applicant limit."
        )

    # Prevent duplicate applications
    application = CastingApplication(
        actor_id=actor.id,
        role_id=role.id
    )

    database.add(application)

    try:
        database.commit()
        database.refresh(application)

    except IntegrityError:
        database.rollback()

        raise HTTPException(
            status_code=409,
            detail="You have already applied for this role."
        )

    return {
        "message": "Application submitted successfully.",
        "application_id": application.id,
        "applicants": applicant_count + 1,
        "applicant_limit": applicant_limit,
        "remaining_slots": applicant_limit - applicant_count - 1
    }
