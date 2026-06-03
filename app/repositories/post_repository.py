from sqlalchemy.orm import selectinload

from app.models import Post
from app.repositories.base_repository import BaseRepository
from app.schemas.post import PostCreate, PostUpdate


class PostRepository(BaseRepository[Post]):
    model = Post

    @property
    def _author_options(self) -> tuple:
        return (selectinload(Post.author),)

    async def get_all(self, *, include_deleted: bool = False) -> list[Post]:
        return await super().get_all(
            include_deleted=include_deleted,
            options=self._author_options,
        )

    async def get_by_id(
        self,
        post_id: int,
        *,
        include_deleted: bool = False,
    ) -> Post | None:
        return await super().get_by_id(
            post_id,
            include_deleted=include_deleted,
            options=self._author_options,
        )

    async def get_by_title(
        self,
        title: str,
        *,
        include_deleted: bool = False,
    ) -> Post | None:
        return await super().get_one_by(
            Post.title,
            title,
            include_deleted=include_deleted,
            options=self._author_options,
        )

    async def create(self, data: PostCreate) -> Post:
        post = Post(
            title=data.title,
            description=data.description,
            author_id=data.author_id,
        )
        self.session.add(post)
        await self.session.commit()
        await self.session.refresh(post)
        return post

    async def update(self, post: Post, data: PostUpdate) -> Post:
        update_data = data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(post, field, value)

        await self.session.commit()
        await self.session.refresh(post)
        return post

    async def delete(self, post_id: int) -> Post:
        post = await self.get_by_id(post_id, include_deleted=True)
        return await self.soft_delete(post)
