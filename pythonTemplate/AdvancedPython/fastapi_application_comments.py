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

DATABASE_URL = "sqlite:///./trg_comments.db"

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


class ApplicationComment(Base):
    __tablename__ = "application_comments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    application_id: Mapped[int] = mapped_column(
        ForeignKey("casting_applications.id")
    )

    reviewer_id: Mapped[int] = mapped_column(Integer)

    comment: Mapped[str] = mapped_column(String(2000))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


Base.metadata.create_all(bind=engine)


class CommentCreate(BaseModel):
    reviewer_id: int = Field(gt=0)
    comment: str = Field(min_length=1, max_length=2000)


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.post(
    "/applications/{application_id}/comments",
    status_code=201
)
def add_comment(
    application_id: int,
    data: CommentCreate,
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

    comment = ApplicationComment(
        application_id=application_id,
        reviewer_id=data.reviewer_id,
        comment=data.comment.strip()
    )

    if not comment.comment:
        raise HTTPException(
            status_code=400,
            detail="Comment cannot be empty."
        )

    database.add(comment)
    database.commit()
    database.refresh(comment)

    return {
        "message": "Comment added successfully.",
        "comment_id": comment.id,
        "application_id": application_id,
        "reviewer_id": comment.reviewer_id,
        "comment": comment.comment,
        "created_at": comment.created_at
    }


@app.get("/applications/{application_id}/comments")
def get_comments(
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
        select(ApplicationComment)
        .where(
            ApplicationComment.application_id == application_id
        )
        .order_by(
            ApplicationComment.created_at.asc(),
            ApplicationComment.id.asc()
        )
    )

    comments = database.scalars(statement).all()

    return {
        "application_id": application_id,
        "total_comments": len(comments),
        "comments": [
            {
                "comment_id": item.id,
                "reviewer_id": item.reviewer_id,
                "comment": item.comment,
                "created_at": item.created_at
            }
            for item in comments
        ]
    }
