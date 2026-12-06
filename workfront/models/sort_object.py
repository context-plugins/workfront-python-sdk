from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SortObject(SdkBaseModel):
    sorted: Optional[bool] = UNSET
    empty: Optional[bool] = UNSET
    unsorted: Optional[bool] = UNSET


class SortObjectDict(TypedDict):
    sorted: NotRequired[bool]
    empty: NotRequired[bool]
    unsorted: NotRequired[bool]
