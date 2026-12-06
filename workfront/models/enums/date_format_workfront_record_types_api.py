from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DateFormatWorkfrontRecordTypesApi(str, Enum):
    LOCALE = "locale"
    STANDARD = "standard"
    FRIENDLY = "friendly"
    EUROPEAN = "european"
    ISO = "iso"

    __str__ = str.__str__


DateFormatWorkfrontRecordTypesApiOrStr: TypeAlias = Annotated[
    DateFormatWorkfrontRecordTypesApi | str, open_enum_validator(DateFormatWorkfrontRecordTypesApi)
]
