from fastapi import FastAPI
from sqlalchemy import (
    create_engine,
    ForeignKey,
    String,
    Integer
)
from sqlalchemy.orm import (
    DeclarativeBase,
    relationship,
    sessionmaker,
    Mapped,
    mapped_column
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


# Production table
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

    # One production can have many casting opportunities
    casting_opportunities: Mapped[list["CastingOpportunity"]] = relationship(
        back_populates="production",
        cascade="all, delete-orphan"
    )


# Casting opportunity table
class CastingOpportunity(Base):
    __tablename__ = "casting_opportunities"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    production_id: Mapped[int] = mapped_column(
        ForeignKey("productions.id"),
        nullable=False
    )

    # Link back to the production
    production: Mapped["Production"] = relationship(
        back_populates="casting_opportunities"
    )


Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "TRG database relationships example"
    }
