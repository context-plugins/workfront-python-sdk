from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisualizationType(str, Enum):
    """Display format: TEXT (default), PROGRESS_BAR, or PROGRESS_CIRCLE"""

    TEXT = "TEXT"
    PROGRESS_BAR = "PROGRESS_BAR"
    PROGRESS_CIRCLE = "PROGRESS_CIRCLE"

    __str__ = str.__str__


VisualizationTypeOrStr: TypeAlias = Annotated[VisualizationType | str, open_enum_validator(VisualizationType)]
