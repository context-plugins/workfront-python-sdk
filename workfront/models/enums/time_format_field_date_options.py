from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeFormatFieldDateOptions(str, Enum):
    H12 = "h12"
    H24 = "h24"

    __str__ = str.__str__


TimeFormatFieldDateOptionsOrStr: TypeAlias = Annotated[
    TimeFormatFieldDateOptions | str, open_enum_validator(TimeFormatFieldDateOptions)
]
