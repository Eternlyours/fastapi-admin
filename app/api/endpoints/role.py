from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.roles import RoleCreate, RoleRead
from app.services.role_service import RoleService


router = APIRouter(
    prefix="/roles",
    tags=["Roles"],
)

@router.get("/", response_model=list[RoleRead], status_code=status.HTTP_200_OK)
async def get_roles(
    session: AsyncSession = Depends(get_db)
):
    service = RoleService(session)
    return await service.get_all_roles()


@router.post("/", response_model=RoleRead, status_code=status.HTTP_201_CREATED)
async def create_roles(
    data: RoleCreate,
    session: AsyncSession = Depends(get_db)
):
    service = RoleService(session)
    return await service.create_role(data)


@router.get('/by-name/{name}', response_model=RoleRead, status_code=status.HTTP_200_OK)
async def get_role_by_name(
    name: str,
    session: AsyncSession = Depends(get_db)
):
    service = RoleService(session)
    return await service.get_by_name(name)


