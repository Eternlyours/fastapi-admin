from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.roles import Role
from app.repositories.role_repository import RoleRepository
from app.schemas.roles import RoleRead, RoleCreate


class RoleService:
    def __init__(self, session: AsyncSession):
        self.repository = RoleRepository(session)
        
    async def get_all_roles(self) -> list[Role]:
        return await self.repository.get_all()
    
    async def create_role(self, data: RoleCreate) -> Role:
        existing_role = await self.repository.get_by_name(data.name)
        if existing_role is not None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Такая роль уже существует!"
            )
        
        return await self.repository.create(
            data=data
        )
    
    async def get_by_name(self, name: str) -> Role:
        role = await self.repository.get_by_name(name)
        if role is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Такой роли нет!"
            )
        return role
        