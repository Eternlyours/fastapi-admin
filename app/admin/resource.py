from dataclasses import dataclass
from typing import Any, Callable

from pydantic import BaseModel

from app.db.base import Base


TransformFn = Callable[[dict[str, Any]], dict[str, Any]]


@dataclass(slots=True)
class AdminResource:
    key: str
    model: type[Base]
    create_schema: type[BaseModel]
    read_schema: type[BaseModel]
    update_schema: type[BaseModel]
    display_name: str
    eager_options: tuple[Any, ...] = ()
    create_transform: TransformFn | None = None
    update_transform: TransformFn | None = None

    def prepare_create_data(self, data: dict[str, Any]) -> dict[str, Any]:
        if self.create_transform is None:
            return data
        return self.create_transform(data)

    def prepare_update_data(self, data: dict[str, Any]) -> dict[str, Any]:
        if self.update_transform is None:
            return data
        return self.update_transform(data)
