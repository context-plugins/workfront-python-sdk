from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleMemberGrantDto(str, Enum):
    """Role to assign to the subject"""

    VIEWER = "viewer"
    EDITOR = "editor"
    MANAGER = "manager"

    __str__ = str.__str__


RoleMemberGrantDtoOrStr: TypeAlias = Annotated[RoleMemberGrantDto | str, open_enum_validator(RoleMemberGrantDto)]
