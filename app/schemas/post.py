from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PostBase(BaseModel):
    title: str = Field(max_length=100)
    description: str
    author_id: int


class PostCreate(PostBase):
    pass


class PostRead(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
    is_deleted: bool
    created_at: datetime
    updated_at: datetime


class PostUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=100)
    description: str | None = None
    author_id: int | None = None
    is_active: bool | None = None
