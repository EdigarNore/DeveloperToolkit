from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

# Database configuration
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


# Production database model
class Production(Base):
    __tablename__ = "productions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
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


# Database session dependency
def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


# Retrieve one production by ID
@app.get("/productions/{production_id}")
def get_production(
    production_id: int,
    database: Session = Depends(get_database)
):

    production = database.get(Production, production_id)

    if production is None:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    return {
        "id": production.id,
        "name": production.name,
        "production_type": production.production_type
    }
