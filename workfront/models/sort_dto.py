from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction_sort_dto import DirectionSortDtoOrStr


class SortDto(SdkBaseModel):
    """Sort specification"""

    field_id: str = Field(alias="fieldId")
    """ID or alias of the field to sort by"""

    direction: Optional[DirectionSortDtoOrStr] = UNSET
    """Sort direction (asc or desc). Defaults to asc if omitted."""


class SortDtoDict(TypedDict):
    field_id: str
    direction: NotRequired[DirectionSortDtoOrStr]
