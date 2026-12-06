from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Wildcard(str, Enum):
    """Set wildcard access mode for a record. Only valid for records."""

    SELECTED_USERS_ONLY = "SELECTED_USERS_ONLY"
    EVERYONE_IN_WORKSPACE = "EVERYONE_IN_WORKSPACE"

    __str__ = str.__str__


WildcardOrStr: TypeAlias = Annotated[Wildcard | str, open_enum_validator(Wildcard)]
