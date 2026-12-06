from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Selected(str, Enum):
    RECORD_TYPE = "RECORD_TYPE"
    RECORD = "RECORD"
    FIELD = "FIELD"
    GROUP = "GROUP"
    FILTER = "FILTER"
    NONE = "NONE"

    __str__ = str.__str__


SelectedOrStr: TypeAlias = Annotated[Selected | str, open_enum_validator(Selected)]
