from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class RoleBase(BaseModel):
    name: str = Field(max_length=100)
    
    
class RoleCreate(RoleBase):
    pass


class RoleRead(RoleBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
    is_deleted: bool
    created_at: datetime
    updated_at: datetime
    

class RoleUpdate(BaseModel):
    name: str | None = Field(default=None, max_length=100)
    is_active: bool | None = Field(default=None)
    
    
class RoleDelete(BaseModel):
    id: int
    is_deleted: bool = True
