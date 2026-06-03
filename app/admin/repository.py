from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.admin.resource import AdminResource
from app.db.base import Base


class AdminRepository:
    def __init__(self, session: AsyncSession, resource: AdminResource):
        self.session = session
        self.resource = resource

    def _build_select(self, *, include_deleted: bool = False):
        stmt = select(self.resource.model)

        for option in self.resource.eager_options:
            stmt = stmt.options(option)

        if not include_deleted:
            stmt = stmt.where(self.resource.model.is_deleted.is_(False))

        return stmt

    async def list(self, *, include_deleted: bool = False) -> list[Base]:
        result = await self.session.execute(
            self._build_select(include_deleted=include_deleted)
        )
        return list(result.scalars().all())

    async def get(self, entity_id: int, *, include_deleted: bool = False) -> Base | None:
        result = await self.session.execute(
            self._build_select(include_deleted=include_deleted).where(
                self.resource.model.id == entity_id
            )
        )
        return result.scalar_one_or_none()

    async def create(self, data: dict[str, object]) -> Base:
        entity = self.resource.model(**data)
        self.session.add(entity)
        await self.session.commit()
        await self.session.refresh(entity)
        return entity

    async def update(self, entity: Base, data: dict[str, object]) -> Base:
        for field, value in data.items():
            setattr(entity, field, value)

        await self.session.commit()
        await self.session.refresh(entity)
        return entity

    async def delete(self, entity: Base) -> Base:
        entity.is_deleted = True
        await self.session.commit()
        await self.session.refresh(entity)
        return entity

    async def rollback(self) -> None:
        await self.session.rollback()
