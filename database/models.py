from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text


class Base(DeclarativeBase):
    pass


class Job(Base):

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)

    title = Column(String)

    company = Column(String)

    location = Column(String)

    salary = Column(String)

    description = Column(Text)

    url = Column(String, unique=True)

    source = Column(String)

    status = Column(String, default="New")