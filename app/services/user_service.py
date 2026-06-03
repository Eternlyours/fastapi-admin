from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.secutiry import get_password_hash
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    def __init__(self, session: AsyncSession):
        self.repository = UserRepository(session)
        
    

    async def get_all_users(self) -> list[User]:
        return await self.repository.get_all()

    async def get_user_by_email(self, email: str) -> User:
        user = await self.repository.get_by_email(email)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Пользователя с таким email нет!",
            )
        return user

    async def get_user_by_id(self, user_id: int) -> User:
        user = await self.repository.get_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Пользователь не найден!",
            )
        return user

    async def create_user(self, user_data: UserCreate) -> User:
        existing_user = await self.repository.get_by_email(user_data.email)
        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пользователь с таким email уже существует!",
            )

        hashed_password = get_password_hash(user_data.hashed_password)
        return await self.repository.create(
            user_data=user_data,
            hashed_password=hashed_password,
        )
        
    async def delete_user(self, user_id: int) -> User:
        user = await self.get_user_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пользователя с таким id нет!",
            )
        return await self.repository.delete(user_id)
            
            
    async def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        user = await self.get_user_by_id(user_id)

        if user_data.email is not None:
            existing = await self.repository.get_by_email(user_data.email)
            if existing is not None and existing.id != user.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Пользователь с таким email уже существует!",
                )

        return await self.repository.update(user, user_data)
