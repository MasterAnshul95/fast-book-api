from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession

DATABASE_URL = "sqlite+aiosqlite:///./phase-4.db"

engine = create_async_engine(DATABASE_URL,echo = True)

AsyncSessionLocal = sessionmaker(
    class_=AsyncSession,
    bind=engine,
    expire_on_commit=False
)

Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session