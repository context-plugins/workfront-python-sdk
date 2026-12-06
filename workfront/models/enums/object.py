from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Object(str, Enum):
    """External object type"""

    PROJECT = "PROJECT"
    PORTFOLIO = "PORTFOLIO"
    PROGRAM = "PROGRAM"
    COMPANY = "COMPANY"
    GROUP = "GROUP"
    TEMPLATE = "TEMPLATE"
    ASSET = "ASSET"
    BRAND = "BRAND"
    ORIGINAL_REQUEST = "ORIGINAL_REQUEST"

    __str__ = str.__str__


ObjectOrStr: TypeAlias = Annotated[Object | str, open_enum_validator(Object)]
