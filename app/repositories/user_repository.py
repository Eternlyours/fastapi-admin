from sqlalchemy.orm import selectinload

from app.models import User
from app.repositories.base_repository import BaseRepository
from app.schemas.user import UserCreate, UserUpdate


class UserRepository(BaseRepository[User]):
    model = User

    @property
    def _role_options(self) -> tuple:
        return (selectinload(User.role),)

    async def get_by_id(
        self,
        user_id: int,
        *,
        include_deleted: bool = False,
    ) -> User | None:
        return await super().get_by_id(
            user_id,
            include_deleted=include_deleted,
            options=self._role_options,
        )

    async def get_all(self, *, include_deleted: bool = False) -> list[User]:
        return await super().get_all(
            include_deleted=include_deleted,
            options=self._role_options,
        )

    async def get_by_email(
        self,
        email: str,
        *,
        include_deleted: bool = False,
    ) -> User | None:
        return await super().get_one_by(
            User.email,
            email,
            include_deleted=include_deleted,
            options=self._role_options,
        )

    async def delete(self, user_id: int) -> User:
        user = await self.get_by_id(user_id, include_deleted=True)
        return await self.soft_delete(user)

    async def update(self, user: User, user_data: UserUpdate) -> User:
        update_data = user_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(user, field, value)

        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def create(self, user_data: UserCreate, hashed_password: str) -> User:
        user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password,
            role_id=user_data.role_id,
            is_active=user_data.is_active,
        )
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
