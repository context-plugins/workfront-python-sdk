from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_coloring import GroupColoring, GroupColoringDict
from .record_coloring import RecordColoring, RecordColoringDict


class Coloring(SdkBaseModel):
    record: Optional[RecordColoring] = UNSET
    group: Optional[GroupColoring] = UNSET


class ColoringDict(TypedDict):
    record: NotRequired[RecordColoringDict]
    group: NotRequired[GroupColoringDict]
