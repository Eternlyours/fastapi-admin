from typing import Any, Generic, TypeVar

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.base import Base


ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    model: type[ModelType]

    def __init__(self, session: AsyncSession):
        self.session = session

    def _build_select(
        self,
        *,
        include_deleted: bool = False,
        options: tuple[Any, ...] = (),
    ) -> Select[tuple[ModelType]]:
        stmt = select(self.model)

        for option in options:
            stmt = stmt.options(option)

        if not include_deleted:
            stmt = stmt.where(self.model.is_deleted.is_(False))

        return stmt

    async def get_all(
        self,
        *,
        include_deleted: bool = False,
        options: tuple[Any, ...] = (),
    ) -> list[ModelType]:
        result = await self.session.execute(
            self._build_select(
                include_deleted=include_deleted,
                options=options,
            )
        )
        return list(result.scalars().all())

    async def get_by_id(
        self,
        entity_id: int,
        *,
        include_deleted: bool = False,
        options: tuple[Any, ...] = (),
    ) -> ModelType | None:
        result = await self.session.execute(
            self._build_select(
                include_deleted=include_deleted,
                options=options,
            ).where(self.model.id == entity_id)
        )
        return result.scalar_one_or_none()

    async def get_one_by(
        self,
        field: Any,
        value: Any,
        *,
        include_deleted: bool = False,
        options: tuple[Any, ...] = (),
    ) -> ModelType | None:
        result = await self.session.execute(
            self._build_select(
                include_deleted=include_deleted,
                options=options,
            ).where(field == value)
        )
        return result.scalar_one_or_none()

    async def soft_delete(self, entity: ModelType) -> ModelType:
        entity.is_deleted = True
        await self.session.commit()
        await self.session.refresh(entity)
        return entity
