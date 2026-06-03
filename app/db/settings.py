from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import AsyncSessionLocal, engine


class DataBaseSettings:
    def __init__(self) -> None:
        self.engine = engine
        self.session_factory = AsyncSessionLocal

    async def dispose(self) -> None:
        await self.engine.dispose()

    async def session_getter(self) -> AsyncGenerator[AsyncSession, None]:
        async with self.session_factory() as session:
            yield session


db_settings = DataBaseSettings()
