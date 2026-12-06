from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisualizationTypeFieldNumberOptions(str, Enum):
    TEXT = "TEXT"
    PROGRESS_BAR = "PROGRESS_BAR"
    PROGRESS_CIRCLE = "PROGRESS_CIRCLE"

    __str__ = str.__str__


VisualizationTypeFieldNumberOptionsOrStr: TypeAlias = Annotated[
    VisualizationTypeFieldNumberOptions | str, open_enum_validator(VisualizationTypeFieldNumberOptions)
]
