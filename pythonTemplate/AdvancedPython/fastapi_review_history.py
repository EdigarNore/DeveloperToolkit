from datetime import datetime, timezone

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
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

DATABASE_URL = "sqlite:///./trg_review_history.db"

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


class ReviewHistory(Base):
    __tablename__ = "review_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    application_id: Mapped[int] = mapped_column(
        ForeignKey("casting_applications.id")
    )

    previous_status: Mapped[str] = mapped_column(String(30))
    new_status: Mapped[str] = mapped_column(String(30))

    reviewer_id: Mapped[int] = mapped_column(Integer)

    review_notes: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True
    )

    changed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


Base.metadata.create_all(bind=engine)


class ReviewUpdate(BaseModel):
    status: str
    reviewer_id: int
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
def update_review(
    application_id: int,
    data: ReviewUpdate,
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

    if previous_status == new_status:
        raise HTTPException(
            status_code=409,
            detail="Application already has this status."
        )

    history = ReviewHistory(
        application_id=application.id,
        previous_status=previous_status,
        new_status=new_status,
        reviewer_id=data.reviewer_id,
        review_notes=data.review_notes
    )

    application.status = new_status

    database.add(history)

    try:
        database.commit()
        database.refresh(history)

    except Exception:
        database.rollback()

        raise HTTPException(
            status_code=500,
            detail="Could not save review history."
        )

    return {
        "message": "Application review recorded.",
        "application_id": application.id,
        "previous_status": previous_status,
        "new_status": new_status,
        "history_id": history.id
    }


@app.get("/applications/{application_id}/history")
def get_review_history(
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

    statement = (
        select(ReviewHistory)
        .where(
            ReviewHistory.application_id == application_id
        )
        .order_by(ReviewHistory.changed_at.asc(), ReviewHistory.id.asc())
    )

    records = database.scalars(statement).all()

    return {
        "application_id": application_id,
        "current_status": application.status,
        "history": [
            {
                "previous_status": record.previous_status,
                "new_status": record.new_status,
                "reviewer_id": record.reviewer_id,
                "review_notes": record.review_notes,
                "changed_at": record.changed_at
            }
            for record in records
        ]
    }
