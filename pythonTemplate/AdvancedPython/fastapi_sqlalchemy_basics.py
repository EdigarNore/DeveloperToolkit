from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

# SQLite database for this learning example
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


# Base class for database models
class Base(DeclarativeBase):
    pass


# Define the database table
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


# Create tables
Base.metadata.create_all(bind=engine)


# Database session dependency
def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


# Retrieve all productions
@app.get("/productions")
def get_productions(
    database: Session = Depends(get_database)
):
    return database.query(Production).all()
