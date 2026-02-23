from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession,  async_sessionmaker
from urllib.parse import quote_plus

password = quote_plus("Rana@2006")
DATABASE_URL = f"postgresql+asyncpg://postgres:{password}@localhost:5432/keells"


engine = create_async_engine(
    DATABASE_URL,
    echo =False, #set to true if you want to see sql statement product by SQLAlchemy ORM
    pool_pre_ping = True,#verify the connections before using them
    future =True
)

async_session = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False
)

async def get_db() -> AsyncGenerator[AsyncSession ,None]:
    async with  async_session() as session:
        try:
            yield  session #yield ba
        finally:
            await session.close()
