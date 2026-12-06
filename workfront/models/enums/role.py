from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role(str, Enum):
    """Role of the subject on this resource"""

    VIEWER = "viewer"
    EDITOR = "editor"
    MANAGER = "manager"

    __str__ = str.__str__


RoleOrStr: TypeAlias = Annotated[Role | str, open_enum_validator(Role)]
