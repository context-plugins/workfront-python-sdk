from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReturnType(str, Enum):
    """Return type of the formula"""

    DATE = "DATE"
    DATETIME = "DATETIME"
    NUMBER = "NUMBER"
    PERCENTAGE = "PERCENTAGE"
    CURRENCY = "CURRENCY"
    TEXT = "TEXT"
    TEXT_ARRAY = "TEXT_ARRAY"

    __str__ = str.__str__


ReturnTypeOrStr: TypeAlias = Annotated[ReturnType | str, open_enum_validator(ReturnType)]
