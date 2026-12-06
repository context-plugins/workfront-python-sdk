from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubjectType(str, Enum):
    """Type of the subject"""

    USER = "user"
    GROUP = "group"
    TEAM = "team"
    ROLE = "role"
    COMPANY = "company"

    __str__ = str.__str__


SubjectTypeOrStr: TypeAlias = Annotated[SubjectType | str, open_enum_validator(SubjectType)]
