from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeFormat(str, Enum):
    """Time format"""

    H12 = "h12"
    H24 = "h24"

    __str__ = str.__str__


TimeFormatOrStr: TypeAlias = Annotated[TimeFormat | str, open_enum_validator(TimeFormat)]
