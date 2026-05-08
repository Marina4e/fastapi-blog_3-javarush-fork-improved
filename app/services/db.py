from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import NullPool

from app.core.config import get_settings

settings = get_settings()

postgres_engine = create_async_engine(
    settings.postgres_database_url,
    echo=settings.debug,
    poolclass=NullPool,
)
AsyncSessionLocal = async_sessionmaker(postgres_engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


def create_mongo_client() -> AsyncIOMotorClient:
    return AsyncIOMotorClient(settings.mongo_database_url)


def get_mongo_db(client: AsyncIOMotorClient) -> AsyncIOMotorDatabase:
    return client[settings.mongo_database_name]
