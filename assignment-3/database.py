from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

DATABASE_URL = "sqlite:///salon.db"

engine = create_engine(DATABASE_URL, echo=False)


class Base(DeclarativeBase):
    pass


class Master(Base):
    __tablename__ = "masters"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    specialization: Mapped[str]


def init_db() -> None:
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if session.scalar(select(Master).limit(1)) is not None:
            return
        session.add_all(
            [
                Master(id=1, name="Анна", specialization="Парикмахер"),
                Master(id=2, name="Мария", specialization="Визажист"),
            ]
        )
        session.commit()


def get_session() -> Session:
    return Session(engine)


def master_to_dict(master: Master) -> dict:
    return {
        "id": master.id,
        "name": master.name,
        "specialization": master.specialization,
    }


def get_masters(specialization: str | None = None) -> list[dict]:
    with get_session() as session:
        query = select(Master)
        if specialization is not None:
            query = query.where(Master.specialization == specialization)
        masters = session.scalars(query).all()
        return [master_to_dict(master) for master in masters]


def get_master(master_id: int) -> dict | None:
    with get_session() as session:
        master = session.get(Master, master_id)
        if master is None:
            return None
        return master_to_dict(master)
