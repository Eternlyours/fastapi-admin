from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import datetime

from app.schemas.roles import RoleRead


class UserBase(BaseModel):
    username: str = Field(max_length=100)
    email: EmailStr = Field()
    is_active: bool = True
    

class UserCreate(UserBase):
    hashed_password: str = Field(min_length=8)
    role_id: int | None = None
    
    
class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int 
    role_id: int | None = None

    is_deleted: bool
    created_at: datetime
    updated_at: datetime
    
    
class UserUpdate(BaseModel):
    username: str | None = Field(default=None, max_length=100)
    email: EmailStr | None = Field(default=None)
    hashed_password: str | None = Field(default=None, min_length=8)
    role_id: int | None = Field(default=None)
    is_active: bool | None = Field(default=None)
    

class UserDelete(BaseModel):
    id: int
    is_deleted: bool = True


class UserRoleRead(UserRead):
    role: RoleRead | None
