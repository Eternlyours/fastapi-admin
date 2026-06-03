from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.post import Post
from app.repositories.post_repository import PostRepository
from app.repositories.user_repository import UserRepository
from app.schemas.post import PostCreate, PostUpdate


class PostService:
    def __init__(self, session: AsyncSession):
        self.repository = PostRepository(session)
        self.user_repository = UserRepository(session)

    async def get_all_posts(self) -> list[Post]:
        return await self.repository.get_all()

    async def get_post_by_id(self, post_id: int) -> Post:
        post = await self.repository.get_by_id(post_id)
        if post is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Пост не найден!",
            )
        return post

    async def get_post_by_title(self, title: str) -> Post:
        post = await self.repository.get_by_title(title)
        if post is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Пост с таким title не найден!",
            )
        return post

    async def create_post(self, data: PostCreate) -> Post:
        existing_post = await self.repository.get_by_title(
            data.title,
            include_deleted=True,
        )
        if existing_post is not None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пост с таким title уже существует!",
            )

        author = await self.user_repository.get_by_id(data.author_id)
        if author is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Автор не найден!",
            )

        return await self.repository.create(data)

    async def update_post(self, post_id: int, data: PostUpdate) -> Post:
        post = await self.get_post_by_id(post_id)

        if data.title is not None:
            existing_post = await self.repository.get_by_title(
                data.title,
                include_deleted=True,
            )
            if existing_post is not None and existing_post.id != post.id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Пост с таким title уже существует!",
                )

        if data.author_id is not None:
            author = await self.user_repository.get_by_id(data.author_id)
            if author is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Автор не найден!",
                )

        return await self.repository.update(post, data)

    async def delete_post(self, post_id: int) -> Post:
        post = await self.get_post_by_id(post_id)
        if post.is_deleted:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пост уже удален!",
            )
        return await self.repository.delete(post_id)
