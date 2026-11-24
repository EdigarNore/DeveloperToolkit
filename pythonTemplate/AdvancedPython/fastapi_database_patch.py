from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_database.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass


class Production(Base):
    __tablename__ = "productions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    production_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )


Base.metadata.create_all(bind=engine)


# Optional fields allow partial updates
class ProductionUpdate(BaseModel):
    name: str | None = None
    production_type: str | None = None


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.patch("/productions/{production_id}")
def patch_production(
    production_id: int,
    updates: ProductionUpdate,
    database: Session = Depends(get_database)
):

    production = database.get(Production, production_id)

    if production is None:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    # Extract only fields supplied by the client
    update_data = updates.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No update information provided."
        )

    # Apply the supplied changes
    for field, value in update_data.items():
        setattr(production, field, value)

    try:
        database.commit()
        database.refresh(production)

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not update production."
        )

    return {
        "message": "Production updated successfully.",
        "production": {
            "id": production.id,
            "name": production.name,
            "production_type": production.production_type
        }
    }
