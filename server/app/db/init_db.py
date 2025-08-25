from app.db.session import engine
from app.db.base import Base
from app.models import users, tasks  # Import all models to register them


async def create_tables():
    """Create all database tables."""
    async with engine.begin() as conn:

        await conn.run_sync(Base.metadata.create_all)
    
    print("Database tables created successfully!")


if __name__ == "__main__":
    import asyncio
    asyncio.run(create_tables())
