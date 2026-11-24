from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, ForeignKey, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    relationship,
    sessionmaker,
    Session,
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


class Actor(Base):
    __tablename__ = "actors"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)

    applications: Mapped[list["CastingApplication"]] = relationship(
        back_populates="actor"
    )


class CastingRole(Base):
    __tablename__ = "casting_roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)

    applications: Mapped[list["CastingApplication"]] = relationship(
        back_populates="role"
    )


class CastingApplication(Base):
    __tablename__ = "casting_applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    actor_id: Mapped[int] = mapped_column(ForeignKey("actors.id"))
    role_id: Mapped[int] = mapped_column(ForeignKey("casting_roles.id"))

    actor: Mapped["Actor"] = relationship(back_populates="applications")
    role: Mapped["CastingRole"] = relationship(back_populates="applications")


Base.metadata.create_all(bind=engine)


class ApplicationCreate(BaseModel):
    actor_id: int
    role_id: int


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.post("/applications", status_code=201)
def create_application(
    data: ApplicationCreate,
    database: Session = Depends(get_database)
):

    actor = database.get(Actor, data.actor_id)
    role = database.get(CastingRole, data.role_id)

    if actor is None:
        raise HTTPException(
            status_code=404,
            detail="Actor not found."
        )

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    application = CastingApplication(
        actor=actor,
        role=role
    )

    database.add(application)

    try:
        database.commit()
        database.refresh(application)

    except Exception:
        database.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not create application."
        )

    return {
        "message": "Application submitted successfully.",
        "application_id": application.id,
        "actor": actor.name,
        "role": role.title
    }
