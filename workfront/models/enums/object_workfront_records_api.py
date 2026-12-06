from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObjectWorkfrontRecordsApi(str, Enum):
    PROJECT = "PROJECT"
    PORTFOLIO = "PORTFOLIO"
    PROGRAM = "PROGRAM"
    COMPANY = "COMPANY"
    GROUP = "GROUP"
    ASSET = "ASSET"

    __str__ = str.__str__


ObjectWorkfrontRecordsApiOrStr: TypeAlias = Annotated[
    ObjectWorkfrontRecordsApi | str, open_enum_validator(ObjectWorkfrontRecordsApi)
]
