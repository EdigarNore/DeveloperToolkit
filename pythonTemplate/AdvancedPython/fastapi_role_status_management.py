from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, Integer
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)

app = FastAPI()

DATABASE_URL = "sqlite:///./trg_role_status.db"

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
    status: Mapped[str] = mapped_column(
        String(20),
        default="OPEN"
    )


Base.metadata.create_all(bind=engine)


class RoleStatusUpdate(BaseModel):
    status: str = Field(
        description="New status: OPEN or CLOSED"
    )


def get_database():
    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()


@app.patch("/roles/{role_id}/status")
def update_role_status(
    role_id: int,
    data: RoleStatusUpdate,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    new_status = data.status.upper()

    if new_status not in ["OPEN", "CLOSED"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be OPEN or CLOSED."
        )

    old_status = role.status

    if old_status == new_status:
        return {
            "message": "Role already has this status.",
            "status": role.status
        }

    role.status = new_status

    database.commit()
    database.refresh(role)

    return {
        "message": "Role status updated successfully.",
        "role_id": role.id,
        "previous_status": old_status,
        "current_status": role.status
    }


@app.get("/roles/{role_id}/status")
def get_role_status(
    role_id: int,
    database: Session = Depends(get_database)
):

    role = database.get(CastingRole, role_id)

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Casting role not found."
        )

    return {
        "role_id": role.id,
        "role_title": role.title,
        "status": role.status
    }
