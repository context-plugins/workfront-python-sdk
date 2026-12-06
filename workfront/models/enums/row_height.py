from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RowHeight(str, Enum):
    """Row height setting for table and calendar views"""

    SHORT = "SHORT"
    COMPACT = "COMPACT"
    MEDIUM = "MEDIUM"
    TALL = "TALL"
    FIT_CONTENT = "FIT_CONTENT"

    __str__ = str.__str__


RowHeightOrStr: TypeAlias = Annotated[RowHeight | str, open_enum_validator(RowHeight)]
