from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.user import UserCreate, UserRead, UserUpdate, UserRoleRead
from app.services.user_service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/", response_model=list[UserRoleRead], status_code=status.HTTP_200_OK)
async def get_users(
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.get_all_users()


@router.post("/", response_model=UserRoleRead, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.create_user(user_data)


@router.get("/by-email/{email}", response_model=UserRoleRead, status_code=status.HTTP_200_OK)
async def get_user_by_email(
    email: str,
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.get_user_by_email(email)


@router.get("/by-id/{id}", response_model=UserRead, status_code=status.HTTP_200_OK)
async def get_user_by_id(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.get_user_by_id(id)


@router.delete("/by-id/{id}/delete", response_model=UserRead, status_code=status.HTTP_200_OK)
async def delete_user(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.delete_user(id)


@router.patch("/by-id/{id}/update", response_model=UserRead)
async def update_user(
    id: int,
    data: UserUpdate,
    session: AsyncSession = Depends(get_db),
):
    service = UserService(session)
    return await service.update_user(id, data)
