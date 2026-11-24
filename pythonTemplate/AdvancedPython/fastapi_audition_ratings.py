
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, UniqueConstraint, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_audition_ratings.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class AuditionRating(Base):
    __tablename__ = "audition_ratings"

    id = Column(Integer, primary_key=True, index=True)
    audition_id = Column(Integer, nullable=False)
    reviewer_id = Column(Integer, nullable=False)
    rating = Column(Integer, nullable=False)
    feedback = Column(String(1000), nullable=True)

    __table_args__ = (
        UniqueConstraint(
            "audition_id",
            "reviewer_id",
            name="unique_reviewer_rating"
        ),
    )


Base.metadata.create_all(bind=engine)


class RatingRequest(BaseModel):
    reviewer_id: int = Field(gt=0)
    rating: int = Field(ge=1, le=10)
    feedback: str | None = Field(default=None, max_length=1000)


class RatingResponse(BaseModel):
    audition_id: int
    reviewer_id: int
    rating: int
    feedback: str | None


@app.post(
    "/auditions/{audition_id}/ratings",
    response_model=RatingResponse
)
def submit_rating(
    audition_id: int,
    request: RatingRequest
):
    database = SessionLocal()

    try:
        existing_rating = database.query(AuditionRating).filter_by(
            audition_id=audition_id,
            reviewer_id=request.reviewer_id
        ).first()

        if existing_rating:
            raise HTTPException(
                status_code=409,
                detail="This reviewer has already rated this audition."
            )

        rating = AuditionRating(
            audition_id=audition_id,
            reviewer_id=request.reviewer_id,
            rating=request.rating,
            feedback=request.feedback
        )

        database.add(rating)
        database.commit()
        database.refresh(rating)

        return RatingResponse(
            audition_id=rating.audition_id,
            reviewer_id=rating.reviewer_id,
            rating=rating.rating,
            feedback=rating.feedback
        )

    except HTTPException:
        raise

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save audition rating."
        )

    finally:
        database.close()


@app.get("/auditions/{audition_id}/ratings")
def get_audition_ratings(audition_id: int):
    database = SessionLocal()

    try:
        ratings = database.query(AuditionRating).filter_by(
            audition_id=audition_id
        ).all()

        if not ratings:
            raise HTTPException(
                status_code=404,
                detail="No ratings found."
            )

        average = sum(item.rating for item in ratings) / len(ratings)

        return {
            "audition_id": audition_id,
            "total_ratings": len(ratings),
            "average_rating": round(average, 2),
            "ratings": [
                {
                    "reviewer_id": item.reviewer_id,
                    "rating": item.rating,
                    "feedback": item.feedback
                }
                for item in ratings
            ]
        }

    finally:
        database.close()
