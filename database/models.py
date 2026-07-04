from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class Base(DeclarativeBase):
    pass


class Job(Base):

    __tablename__ = "jobs"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str]

    company: Mapped[str]

    location: Mapped[str]

    source: Mapped[str]

    status: Mapped[str]

    url: Mapped[str]