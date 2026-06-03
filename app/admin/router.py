from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.admin.registry import admin_registry
from app.admin.resource import AdminResource
from app.admin.service import AdminService
from app.db.session import get_db


class AdminRouter:
    def __init__(self) -> None:
        self.router = APIRouter(prefix="/admin", tags=["Admin"])
        self._register_resources()

    def _register_resources(self) -> None:
        for resource in admin_registry.get_all():
            self.router.include_router(self._build_resource_router(resource))

    def _build_resource_router(self, resource: AdminResource) -> APIRouter:
        read_schema = resource.read_schema
        create_schema = resource.create_schema
        update_schema = resource.update_schema

        router = APIRouter(
            prefix=f"/{resource.key}",
            tags=[f"Admin {resource.key}"],
        )

        @router.get(
            "/",
            response_model=list[read_schema],
            status_code=status.HTTP_200_OK,
            name=f"list_{resource.key}",
        )
        async def list_entities(
            session: AsyncSession = Depends(get_db),
        ):
            service = AdminService(session, resource)
            return await service.list()

        @router.post(
            "/",
            response_model=read_schema,
            status_code=status.HTTP_201_CREATED,
            name=f"create_{resource.key}",
        )
        async def create_entity(
            payload: create_schema,
            session: AsyncSession = Depends(get_db),
        ):
            service = AdminService(session, resource)
            return await service.create(payload)

        @router.get(
            "/{entity_id}",
            response_model=read_schema,
            status_code=status.HTTP_200_OK,
            name=f"get_{resource.key}",
        )
        async def get_entity(
            entity_id: int,
            session: AsyncSession = Depends(get_db),
        ):
            service = AdminService(session, resource)
            return await service.get(entity_id)

        @router.patch(
            "/{entity_id}",
            response_model=read_schema,
            status_code=status.HTTP_200_OK,
            name=f"update_{resource.key}",
        )
        async def update_entity(
            entity_id: int,
            payload: update_schema,
            session: AsyncSession = Depends(get_db),
        ):
            service = AdminService(session, resource)
            return await service.update(entity_id, payload)

        @router.delete(
            "/{entity_id}",
            response_model=read_schema,
            status_code=status.HTTP_200_OK,
            name=f"delete_{resource.key}",
        )
        async def delete_entity(
            entity_id: int,
            session: AsyncSession = Depends(get_db),
        ):
            service = AdminService(session, resource)
            return await service.delete(entity_id)

        return router


admin_router = AdminRouter().router
