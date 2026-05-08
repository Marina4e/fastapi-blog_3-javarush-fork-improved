from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env."""

    app_name: str = "FastAPI Blog"
    app_version: str = "1.0.0"
    debug: bool = False

    postgres_database_url: str = Field(
        default="postgresql+asyncpg://postgres:postgres@localhost:5432/postgres",
        description="Async SQLAlchemy URL used by the FastAPI application.",
    )
    alembic_database_url: str = Field(
        default="postgresql+psycopg2://postgres:postgres@localhost:5432/postgres",
        description="Sync SQLAlchemy URL used by Alembic migrations.",
    )
    redis_url: str = "redis://localhost:6379/0"
    mongo_database_url: str = "mongodb://localhost:27017/"
    mongo_database_name: str = "blog"

    jwt_secret_key: str = "change-me-in-.env"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"

    seed_demo_data: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
