from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverImage(SdkBaseModel):
    url: Optional[str] = UNSET
    position: Optional[int] = UNSET


class CoverImageDict(TypedDict):
    url: NotRequired[str]
    position: NotRequired[int]
