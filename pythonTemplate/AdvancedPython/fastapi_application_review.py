from datetime import datetime, timezone

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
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

DATABASE_URL = "sqlite:///./trg_review.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class CastingApplication(Base):
    __tablename__ = "casting_applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(Integer)
    role_id: Mapped[int] = mapped_column(Integer)

    status: Mapped[str] = mapped_column(
        String(30),
        default="SUBMITTED"
    )

    review_notes: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True
    )

    reviewed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )


Base.metadata.create_all(bind=engine)


class ApplicationReviewUpdate(BaseModel):
    status: str
    review_notes: str | None = Field(
        default=None,
        max_length=1000
    )


VALID_STATUSES = {
    "SUBMITTED",
    "UNDER_REVIEW",
    "SHORTLISTED",
    "REJECTED",
    "SELECTED"
}


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.patch("/applications/{application_id}/review")
def update_application_review(
    application_id: int,
    data: ApplicationReviewUpdate,
    database: Session = Depends(get_database)
):

    application = database.get(
        CastingApplication,
        application_id
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found."
        )

    new_status = data.status.upper()

    if new_status not in VALID_STATUSES:
        raise HTTPException(
            status_code=400,
            detail="Invalid application status."
        )

    previous_status = application.status

    application.status = new_status
    application.review_notes = data.review_notes
    application.reviewed_at = datetime.now(timezone.utc)

    database.commit()
    database.refresh(application)

    return {
        "message": "Application review updated.",
        "application_id": application.id,
        "previous_status": previous_status,
        "current_status": application.status,
        "review_notes": application.review_notes,
        "reviewed_at": application.reviewed_at
    }


@app.get("/applications/{application_id}/review")
def get_application_review(
    application_id: int,
    database: Session = Depends(get_database)
):

    application = database.get(
        CastingApplication,
        application_id
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found."
        )

    return {
        "application_id": application.id,
        "actor_id": application.actor_id,
        "role_id": application.role_id,
        "status": application.status,
        "review_notes": application.review_notes,
        "reviewed_at": application.reviewed_at
    }
