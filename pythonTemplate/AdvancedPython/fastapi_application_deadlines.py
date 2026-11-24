from datetime import datetime, timezone

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, Integer, DateTime
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_deadlines.db"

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

    application_deadline: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )


Base.metadata.create_all(bind=engine)


class DeadlineUpdate(BaseModel):
    deadline: datetime = Field(
        description="New application deadline in ISO 8601 format"
    )


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


def get_current_time():
    return datetime.now(timezone.utc)


@app.get("/roles/{role_id}/deadline")
def check_deadline(
    role_id: int,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    deadline = role.application_deadline

    # SQLite may return a naive datetime even when timezone=True.
    if deadline.tzinfo is None:
        deadline = deadline.replace(tzinfo=timezone.utc)

    expired = get_current_time() >= deadline

    return {
        "role_id": role.id,
        "role_title": role.title,
        "deadline": deadline.isoformat(),
        "deadline_passed": expired,
        "availability": "CLOSED" if expired else "OPEN"
    }


@app.patch("/roles/{role_id}/deadline")
def update_deadline(
    role_id: int,
    data: DeadlineUpdate,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    if data.deadline.tzinfo is None:
        raise HTTPException(
            status_code=400,
            detail="Deadline must include a timezone."
        )

    if data.deadline <= get_current_time():
        raise HTTPException(
            status_code=400,
            detail="New deadline must be in the future."
        )

    role.application_deadline = data.deadline

    database.commit()
    database.refresh(role)

    return {
        "message": "Application deadline updated.",
        "role_id": role.id,
        "new_deadline": role.application_deadline.isoformat()
    }
