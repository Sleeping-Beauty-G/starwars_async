from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite+aiosqlite:///starwars.db"

engine = create_async_engine(DATABASE_URL)

Session = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)