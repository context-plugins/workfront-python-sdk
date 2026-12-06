from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Permission(str, Enum):
    MANAGE = "manage"
    EDIT = "edit"
    VIEW = "view"
    NONE = "none"

    __str__ = str.__str__


PermissionOrStr: TypeAlias = Annotated[Permission | str, open_enum_validator(Permission)]
