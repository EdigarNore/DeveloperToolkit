
from enum import Enum

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Enum as SQLAlchemyEnum
from sqlalchemy import Integer, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_audition_shortlisting.db"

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


class ShortlistStatus(str, Enum):
    UNDER_REVIEW = "UNDER_REVIEW"
    SHORTLISTED = "SHORTLISTED"
    REJECTED = "REJECTED"


class AuditionShortlist(Base):
    __tablename__ = "audition_shortlists"

    audition_id = Column(Integer, primary_key=True)
    status = Column(
        SQLAlchemyEnum(ShortlistStatus),
        default=ShortlistStatus.UNDER_REVIEW,
        nullable=False
    )


Base.metadata.create_all(bind=engine)


class ShortlistRequest(BaseModel):
    status: ShortlistStatus


class ShortlistResponse(BaseModel):
    audition_id: int
    status: ShortlistStatus


@app.patch(
    "/auditions/{audition_id}/shortlist",
    response_model=ShortlistResponse
)
def update_shortlist(
    audition_id: int,
    request: ShortlistRequest
):
    database = SessionLocal()

    try:
        audition = database.get(
            AuditionShortlist,
            audition_id
        )

        if audition is None:
            audition = AuditionShortlist(
                audition_id=audition_id,
                status=request.status
            )
            database.add(audition)
        else:
            audition.status = request.status

        database.commit()
        database.refresh(audition)

        return ShortlistResponse(
            audition_id=audition.audition_id,
            status=audition.status
        )

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update audition shortlist."
        )

    finally:
        database.close()


@app.get("/auditions/shortlisted")
def get_shortlisted_auditions():
    database = SessionLocal()

    try:
        auditions = database.query(AuditionShortlist).filter_by(
            status=ShortlistStatus.SHORTLISTED
        ).all()

        return {
            "total": len(auditions),
            "shortlisted_auditions": [
                {
                    "audition_id": audition.audition_id,
                    "status": audition.status.value
                }
                for audition in auditions
            ]
        }

    finally:
        database.close()
