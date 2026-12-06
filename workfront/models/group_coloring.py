from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selected_group_coloring import SelectedGroupColoringOrStr


class GroupColoring(SdkBaseModel):
    selected: Optional[SelectedGroupColoringOrStr] = UNSET


class GroupColoringDict(TypedDict):
    selected: NotRequired[SelectedGroupColoringOrStr]
