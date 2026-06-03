from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.post import PostCreate, PostRead, PostUpdate
from app.services.post_service import PostService


router = APIRouter(
    prefix="/posts",
    tags=["Posts"],
)


@router.get("/", response_model=list[PostRead], status_code=status.HTTP_200_OK)
async def get_posts(
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.get_all_posts()


@router.post("/", response_model=PostRead, status_code=status.HTTP_201_CREATED)
async def create_post(
    data: PostCreate,
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.create_post(data)


@router.get("/by-id/{id}", response_model=PostRead, status_code=status.HTTP_200_OK)
async def get_post_by_id(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.get_post_by_id(id)


@router.get(
    "/by-title/{title}",
    response_model=PostRead,
    status_code=status.HTTP_200_OK,
)
async def get_post_by_title(
    title: str,
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.get_post_by_title(title)


@router.patch("/by-id/{id}/update", response_model=PostRead)
async def update_post(
    id: int,
    data: PostUpdate,
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.update_post(id, data)


@router.delete("/by-id/{id}/delete", response_model=PostRead, status_code=status.HTTP_200_OK)
async def delete_post(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    service = PostService(session)
    return await service.delete_post(id)
