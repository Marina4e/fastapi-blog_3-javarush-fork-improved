from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from app.services.db import AsyncSessionLocal, create_mongo_client, get_mongo_db, postgres_engine
from app.models.article import Article
from app.routers import article, users
import redis.asyncio as redis

from app.core.config import get_settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    if settings.seed_demo_data:
        async with AsyncSessionLocal() as session:
            seed = await session.get(Article, 1)
            if not seed:
                session.add(Article(id=1, name="FastAPI For Beginners", body="some text", user_id=1))
                await session.commit()

    app.state.mongo_client = create_mongo_client()
    database = get_mongo_db(app.state.mongo_client)
    await database.get_collection("articles").create_index("name", unique=True, background=True)

    app.state.redis = redis.from_url(settings.redis_url, decode_responses=True)
    yield
    await app.state.redis.aclose()
    app.state.mongo_client.close()
    await postgres_engine.dispose()


settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)


@app.get("/", tags=["health"])
async def root() -> dict[str, str]:
    return {"message": "FastAPI Blog is running"}


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready", tags=["health"])
async def ready() -> dict[str, str]:
    async with AsyncSessionLocal() as session:
        await session.execute(text("SELECT 1"))
    return {"status": "ready"}

app.include_router(users.router)
app.include_router(article.router)
app.mount("/frontend", StaticFiles(directory="app/frontend", html=True), name="frontend")

