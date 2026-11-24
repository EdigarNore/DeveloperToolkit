from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import (
    create_engine,
    ForeignKey,
    String,
    Integer,
    select,
    func
)
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_role_availability.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class CastingRole(Base):
    __tablename__ = "casting_roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    role_type: Mapped[str] = mapped_column(String(30))
    status: Mapped[str] = mapped_column(
        String(20),
        default="OPEN"
    )


class CastingApplication(Base):
    __tablename__ = "casting_applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    role_id: Mapped[int] = mapped_column(
        ForeignKey("casting_roles.id")
    )


Base.metadata.create_all(bind=engine)


ROLE_LIMITS = {
    "main": 100,
    "supporting": 50,
    "minor": 20
}


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.get("/roles/{role_id}/availability")
def check_role_availability(
    role_id: int,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    role_type = role.role_type.lower()

    if role_type not in ROLE_LIMITS:
        raise HTTPException(
            status_code=400,
            detail="Invalid role category."
        )

    applicant_count = database.scalar(
        select(func.count())
        .select_from(CastingApplication)
        .where(CastingApplication.role_id == role.id)
    )

    applicant_limit = ROLE_LIMITS[role_type]

    if role.status == "CLOSED":
        availability = "CLOSED"

    elif applicant_count >= applicant_limit:
        availability = "FULL"

    else:
        availability = "OPEN"

    return {
        "role_id": role.id,
        "role_title": role.title,
        "availability": availability,
        "applicants": applicant_count,
        "applicant_limit": applicant_limit,
        "remaining_slots": max(
            applicant_limit - applicant_count,
            0
        )
    }


@app.patch("/roles/{role_id}/close")
def close_role(
    role_id: int,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    role.status = "CLOSED"

    database.commit()

    return {
        "message": "Casting role closed successfully.",
        "role_id": role.id,
        "status": role.status
    }
