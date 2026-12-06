from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction import DirectionOrStr


class RecordSorting(SdkBaseModel):
    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    direction: Optional[DirectionOrStr] = UNSET


class RecordSortingDict(TypedDict):
    field_id: NotRequired[str]
    direction: NotRequired[DirectionOrStr]
