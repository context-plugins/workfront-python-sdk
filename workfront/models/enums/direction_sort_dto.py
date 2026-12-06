from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionSortDto(str, Enum):
    """Sort direction (asc or desc). Defaults to asc if omitted."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


DirectionSortDtoOrStr: TypeAlias = Annotated[DirectionSortDto | str, open_enum_validator(DirectionSortDto)]
