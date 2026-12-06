from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DateFormatFieldDateOptions(str, Enum):
    LOCALE = "locale"
    STANDARD = "standard"
    FRIENDLY = "friendly"
    EUROPEAN = "european"
    ISO = "iso"
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"

    __str__ = str.__str__


DateFormatFieldDateOptionsOrStr: TypeAlias = Annotated[
    DateFormatFieldDateOptions | str, open_enum_validator(DateFormatFieldDateOptions)
]
