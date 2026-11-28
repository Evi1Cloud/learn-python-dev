from sqlalchemy import ForeignKey, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship

DATABASE_URL = "sqlite:///salon.db"

engine = create_engine(DATABASE_URL, echo=False)


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    services: Mapped[list["Service"]] = relationship(back_populates="category")


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    title: Mapped[str]
    desc: Mapped[str]
    duration: Mapped[int]
    price: Mapped[float]
    category: Mapped[Category] = relationship(back_populates="services")


def init_db() -> None:
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if session.scalar(select(Category).limit(1)) is not None:
            return
        session.add_all(
            [
                Category(id=1, name="Стрижки и укладки"),
                Category(id=2, name="Маникюр и педикюр"),
                Category(id=3, name="Брови и ресницы"),
                Category(id=4, name="Спа-процедуры"),
            ]
        )
        session.commit()


def category_exists(category_id: int) -> bool:
    with Session(engine) as session:
        return session.get(Category, category_id) is not None


def create_service(
    category_id: int,
    title: str,
    desc: str,
    duration: int,
    price: float,
) -> dict:
    with Session(engine) as session:
        service = Service(
            category_id=category_id,
            title=title,
            desc=desc,
            duration=duration,
            price=price,
        )
        session.add(service)
        session.commit()
        session.refresh(service)
        return {
            "id": service.id,
            "categoryId": service.category_id,
            "title": service.title,
            "desc": service.desc,
            "duration": service.duration,
            "price": service.price,
        }
