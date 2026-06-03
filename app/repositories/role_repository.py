from app.models import Role
from app.repositories.base_repository import BaseRepository
from app.schemas.roles import RoleCreate


class RoleRepository(BaseRepository[Role]):
    model = Role

    async def get_by_name(
        self,
        name: str,
        *,
        include_deleted: bool = False,
    ) -> Role | None:
        return await super().get_one_by(
            Role.name,
            name,
            include_deleted=include_deleted,
        )

    async def create(self, data: RoleCreate) -> Role:
        role = Role(name=data.name)
        self.session.add(role)
        await self.session.commit()
        await self.session.refresh(role)
        return role
