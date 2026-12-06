from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimelineLayout(str, Enum):
    """Layout for timeline views: 'stacked' or 'swimlane'"""

    STACKED = "stacked"
    SWIMLANE = "swimlane"

    __str__ = str.__str__


TimelineLayoutOrStr: TypeAlias = Annotated[TimelineLayout | str, open_enum_validator(TimelineLayout)]
