import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass, sessionmaker

load_dotenv()


class Base(MappedAsDataclass, DeclarativeBase):
    pass


engine = create_engine(os.getenv("DB_URL"), echo=True)

SessionLocal = sessionmaker(bind=engine)


def get_session():
    return SessionLocal()
