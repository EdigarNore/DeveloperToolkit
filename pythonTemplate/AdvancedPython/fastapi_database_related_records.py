from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, ForeignKey, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    relationship,
    sessionmaker,
    Session,
    Mapped,
    mapped_column,
    selectinload
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_relationships.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class Production(Base):
    __tablename__ = "productions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)

    casting_opportunities: Mapped[list["CastingOpportunity"]] = relationship(
        back_populates="production"
    )


class CastingOpportunity(Base):
    __tablename__ = "casting_opportunities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)

    production_id: Mapped[int] = mapped_column(
        ForeignKey("productions.id"),
        nullable=False
    )

    production: Mapped["Production"] = relationship(
        back_populates="casting_opportunities"
    )


Base.metadata.create_all(bind=engine)


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.get("/productions/{production_id}")
def get_production(
    production_id: int,
    database: Session = Depends(get_database)
):

    production = (
        database.query(Production)
        .options(selectinload(Production.casting_opportunities))
        .filter(Production.id == production_id)
        .first()
    )

    if production is None:
        raise HTTPException(
            status_code=404,
            detail="Production not found."
        )

    return {
        "id": production.id,
        "name": production.name,
        "casting_opportunities": [
            {
                "id": opportunity.id,
                "title": opportunity.title
            }
            for opportunity in production.casting_opportunities
        ]
    }
