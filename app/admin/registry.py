from sqlalchemy.orm import selectinload

from app.admin.resource import AdminResource
from app.core.security import get_password_hash
from app.models import Role, User
from app.schemas.roles import RoleCreate, RoleRead, RoleUpdate
from app.schemas.user import UserCreate, UserRoleRead, UserUpdate


def _prepare_user_create_data(data: dict[str, object]) -> dict[str, object]:
    password = str(data.pop("password"))
    data["hashed_password"] = get_password_hash(password)
    return data


class AdminRegistry:
    def __init__(self) -> None:
        self._resources: dict[str, AdminResource] = {}

    def register(self, resource: AdminResource) -> None:
        self._resources[resource.key] = resource

    def get_all(self) -> list[AdminResource]:
        return list(self._resources.values())


admin_registry = AdminRegistry()

admin_registry.register(
    AdminResource(
        key="users",
        model=User,
        create_schema=UserCreate,
        read_schema=UserRoleRead,
        update_schema=UserUpdate,
        display_name="Пользователь",
        eager_options=(selectinload(User.role),),
        create_transform=_prepare_user_create_data,
    )
)

admin_registry.register(
    AdminResource(
        key="roles",
        model=Role,
        create_schema=RoleCreate,
        read_schema=RoleRead,
        update_schema=RoleUpdate,
        display_name="Роль",
    )
)
