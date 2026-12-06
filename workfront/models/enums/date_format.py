from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DateFormat(str, Enum):
    """Date format"""

    LOCALE = "locale"
    STANDARD = "standard"
    FRIENDLY = "friendly"
    EUROPEAN = "european"
    ISO = "iso"
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"

    __str__ = str.__str__


DateFormatOrStr: TypeAlias = Annotated[DateFormat | str, open_enum_validator(DateFormat)]
