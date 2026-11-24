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

DATABASE_URL = "sqlite:///./trg_many_to_many.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


# Association table represented as a model
class CastingApplication(Base):
    __tablename__ = "casting_applications"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    actor_id: Mapped[int] = mapped_column(
        ForeignKey("actors.id")
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("casting_roles.id")
    )

    actor: Mapped["Actor"] = relationship(
        back_populates="applications"
    )

    role: Mapped["CastingRole"] = relationship(
        back_populates="applications"
    )


class Actor(Base):
    __tablename__ = "actors"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    applications: Mapped[list["CastingApplication"]] = relationship(
        back_populates="actor"
    )


class CastingRole(Base):
    __tablename__ = "casting_roles"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    applications: Mapped[list["CastingApplication"]] = relationship(
        back_populates="role"
    )


Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "TRG many-to-many relationship example"
    }
