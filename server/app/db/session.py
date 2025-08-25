from sqlalchemy.ext.asyncio import create_async_engine
from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker
from app.core.config import settings
__all__ = ["Session", "get_session", "engine"]
engine = create_async_engine(settings.database_url, echo=settings.debug)

Session = async_sessionmaker(engine)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with Session() as session:
        yield session