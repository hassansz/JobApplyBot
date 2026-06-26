from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config import DATABASE

engine = create_engine(
    DATABASE,
    echo=False
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)