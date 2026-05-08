from datetime import datetime

from pydantic import BaseModel, Field, field_validator
from pydantic import ConfigDict


class BaseArticle(BaseModel):
    name: str = Field(min_length=10, max_length=258, examples=["FastAPI for Beginners"])
    body: str | None = Field(default=None, examples=["Short article text."])
    user_id: int = Field(gt=0)


class ArticleGet(BaseArticle):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


class ArticleCreate(BaseArticle):
    name: str = Field(
        min_length=10,
        max_length=258,
        description="The word 'Django' is intentionally forbidden for validation practice.",
    )

    @field_validator("name")
    @classmethod
    def validate_name_not_django(cls, value: str) -> str:
        if "django" in value.lower():
            raise ValueError("Django cannot be in article name")
        return value


class ArticleUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=10, max_length=258)
    body: str | None = None
    user_id: int | None = Field(default=None, gt=0)

    @field_validator("name")
    @classmethod
    def validate_name_not_django(cls, value: str | None) -> str | None:
        if value is not None and "django" in value.lower():
            raise ValueError("Django cannot be in article name")
        return value
