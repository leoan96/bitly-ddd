import os


from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase

from services.shared.constant import HOUR

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


if not DATABASE_URL:
    raise RuntimeError("Database failed to start. Invalid database url.")


engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True,
    pool_size=10,
    max_overflow=10,
    pool_timeout=20,
    pool_recycle=HOUR,
)

SessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, autocommit=False, autoflush=False
)


# Base class for models
class Base(DeclarativeBase):
    pass


# Database connection dependency
async def get_db():
    async with SessionLocal() as session:
        yield session
