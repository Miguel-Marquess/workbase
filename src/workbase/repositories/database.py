from src.workbase.core import settings
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession 

settings = settings.Settings()

engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_session() -> AsyncGenerator[AsyncSession, None]: #pragma: no cover
    async with async_session() as session:
        try: 
            yield session
            await session.commit()
        except Exception:
            session.rollback()
            raise