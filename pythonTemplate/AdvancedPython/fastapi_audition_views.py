
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Integer, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_audition_views.db"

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


class AuditionView(Base):
    __tablename__ = "audition_views"

    audition_id = Column(Integer, primary_key=True)
    view_count = Column(Integer, default=0, nullable=False)


Base.metadata.create_all(bind=engine)


class ViewResponse(BaseModel):
    audition_id: int
    view_count: int


@app.post(
    "/auditions/{audition_id}/view",
    response_model=ViewResponse
)
def record_audition_view(audition_id: int):
    database = SessionLocal()

    try:
        audition = database.get(AuditionView, audition_id)

        if audition is None:
            audition = AuditionView(
                audition_id=audition_id,
                view_count=1
            )
            database.add(audition)
        else:
            audition.view_count += 1

        database.commit()
        database.refresh(audition)

        return ViewResponse(
            audition_id=audition.audition_id,
            view_count=audition.view_count
        )

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not record audition view."
        )

    finally:
        database.close()


@app.get(
    "/auditions/{audition_id}/views",
    response_model=ViewResponse
)
def get_audition_views(audition_id: int):
    database = SessionLocal()

    try:
        audition = database.get(AuditionView, audition_id)

        if audition is None:
            raise HTTPException(
                status_code=404,
                detail="No view records found."
            )

        return ViewResponse(
            audition_id=audition.audition_id,
            view_count=audition.view_count
        )

    finally:
        database.close()
