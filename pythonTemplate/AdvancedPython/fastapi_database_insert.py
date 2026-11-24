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


# Database base class
class Base(DeclarativeBase):
    pass


# Database model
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


# Request body model
class ProductionCreate(BaseModel):
    name: str
    production_type: str


# Database session dependency
def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


# Insert a production
@app.post("/productions", status_code=201)
def create_production(
    production: ProductionCreate,
    database: Session = Depends(get_database)
):

    new_production = Production(
        name=production.name,
        production_type=production.production_type
    )

    database.add(new_production)

    try:
        database.commit()
        database.refresh(new_production)

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save production."
        )

    return {
        "message": "Production created successfully.",
        "id": new_production.id,
        "name": new_production.name,
        "production_type": new_production.production_type
    }
