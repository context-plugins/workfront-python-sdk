from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_coloring import GroupColoring, GroupColoringDict
from .record_coloring import RecordColoring, RecordColoringDict


class ColoringViewMetadataDto(SdkBaseModel):
    """Coloring configuration for conditional formatting"""

    record: Optional[RecordColoring] = UNSET
    group: Optional[GroupColoring] = UNSET


class ColoringViewMetadataDtoDict(TypedDict):
    record: NotRequired[RecordColoringDict]
    group: NotRequired[GroupColoringDict]
