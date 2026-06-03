from fastapi import HTTPException, status
from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.admin.repository import AdminRepository
from app.admin.resource import AdminResource
from app.db.base import Base


class AdminService:
    def __init__(self, session: AsyncSession, resource: AdminResource):
        self.repository = AdminRepository(session, resource)
        self.resource = resource

    async def list(self) -> list[Base]:
        return await self.repository.list()

    async def get(self, entity_id: int) -> Base:
        entity = await self.repository.get(entity_id)
        if entity is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{self.resource.display_name} не найден.",
            )
        return entity

    async def create(self, payload: BaseModel) -> Base:
        data = self.resource.prepare_create_data(
            payload.model_dump(exclude_unset=True)
        )
        try:
            return await self.repository.create(data)
        except IntegrityError:
            await self.repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Не удалось создать сущность '{self.resource.display_name}'.",
            ) from None

    async def update(self, entity_id: int, payload: BaseModel) -> Base:
        entity = await self.get(entity_id)
        data = self.resource.prepare_update_data(
            payload.model_dump(exclude_unset=True)
        )
        try:
            return await self.repository.update(entity, data)
        except IntegrityError:
            await self.repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Не удалось обновить сущность '{self.resource.display_name}'.",
            ) from None

    async def delete(self, entity_id: int) -> Base:
        entity = await self.repository.get(entity_id, include_deleted=True)
        if entity is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{self.resource.display_name} не найден.",
            )
        if entity.is_deleted:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"{self.resource.display_name} уже удален.",
            )
        return await self.repository.delete(entity)
