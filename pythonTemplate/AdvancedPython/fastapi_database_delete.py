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


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.delete("/productions/{production_id}")
def delete_production(
    production_id: int,
    database: Session = Depends(get_database)
):

    production = database.get(Production, production_id)

    if production is None:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    try:
        database.delete(production)
        database.commit()

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not delete production."
        )

    return {
        "message": "Production deleted successfully.",
        "deleted_id": production_id
    }
