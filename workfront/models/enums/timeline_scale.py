from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimelineScale(str, Enum):
    """Timeline scale type for timeline views"""

    YEAR = "YEAR"
    QUARTER = "QUARTER"
    MONTH = "MONTH"
    WEEK = "WEEK"

    __str__ = str.__str__


TimelineScaleOrStr: TypeAlias = Annotated[TimelineScale | str, open_enum_validator(TimelineScale)]
