from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePermissionSubjectDto(str, Enum):
    """Type of the subject"""

    USER = "USER"
    GROUP = "GROUP"
    TEAM = "TEAM"
    ROLE = "ROLE"
    COMPANY = "COMPANY"

    __str__ = str.__str__


TypePermissionSubjectDtoOrStr: TypeAlias = Annotated[
    TypePermissionSubjectDto | str, open_enum_validator(TypePermissionSubjectDto)
]
