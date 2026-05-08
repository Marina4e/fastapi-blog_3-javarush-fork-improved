from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from app.schemas.article import ArticleGet, ArticleCreate, ArticleUpdate
from app.services.db import get_db
from app.models.article import Article
from app.services.redis import get_redis_db, save_articles_cache, get_articles_cached, invalidate_article_cache
from redis.asyncio.client import Redis
import json

router = APIRouter(prefix="/api", tags=["articles"])


@router.get("/articles/{article_id}", response_model=ArticleGet)
@router.get("/article/{article_id}", response_model=ArticleGet, include_in_schema=False)
async def get_article(article_id: int, db: AsyncSession = Depends(get_db)):
    article = await db.get(Article, article_id)
    if not article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article was not found")
    return article


@router.get("/articles", response_model=list[ArticleGet])
async def search_articles(
    db: AsyncSession = Depends(get_db),
    redis_client: Redis = Depends(get_redis_db),
    q: str | None = Query(default=None, min_length=2, description="Search in article names."),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
):
    can_use_cache = q is None and skip == 0 and limit == 20
    articles_cached = await get_articles_cached(redis_client) if can_use_cache else None
    if articles_cached is not None:
        return json.loads(articles_cached)

    query = select(Article).order_by(Article.id).offset(skip).limit(limit)
    if q:
        query = query.where(Article.name.ilike(f"%{q}%"))
    articles = (await db.scalars(query)).all()

    if can_use_cache:
        await save_articles_cache(articles, redis_client)
    return articles

@router.post("/articles", response_model=ArticleGet, status_code=201)
@router.post("/article/", response_model=ArticleGet, status_code=201, include_in_schema=False)
async def create_article(
        article: ArticleCreate,
        db: AsyncSession = Depends(get_db),
        redis_client: Redis = Depends(get_redis_db)
):
    db_article = Article(**article.model_dump(exclude_unset=True))
    db.add(db_article)
    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(
            status.HTTP_409_CONFLICT,
            "Article with this name or id already exists",
        ) from exc
    await db.refresh(db_article)
    await invalidate_article_cache(redis_client)
    return db_article


@router.patch("/articles/{article_id}", response_model=ArticleGet)
@router.put("/article/{article_id}", response_model=ArticleGet, include_in_schema=False)
async def update_article(
        article_id: int,
        article: ArticleUpdate,
        db: AsyncSession = Depends(get_db),
        redis_client: Redis = Depends(get_redis_db)
):
    db_article = await db.get(Article, article_id)
    if not db_article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article was not found")
    for key, value in article.model_dump(exclude_unset=True).items():
        setattr(db_article, key, value)
    try:
        await db.commit()
    except IntegrityError as exc:
        await db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Article with this name already exists") from exc
    await db.refresh(db_article)
    await invalidate_article_cache(redis_client)
    return db_article


@router.delete("/articles/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_article(
    article_id: int,
    db: AsyncSession = Depends(get_db),
    redis_client: Redis = Depends(get_redis_db),
) -> None:
    db_article = await db.get(Article, article_id)
    if not db_article:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Article was not found")
    await db.delete(db_article)
    await db.commit()
    await invalidate_article_cache(redis_client)
