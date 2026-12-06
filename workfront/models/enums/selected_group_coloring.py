from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectedGroupColoring(str, Enum):
    DEFAULT = "DEFAULT"
    FIELD = "FIELD"

    __str__ = str.__str__


SelectedGroupColoringOrStr: TypeAlias = Annotated[
    SelectedGroupColoring | str, open_enum_validator(SelectedGroupColoring)
]
