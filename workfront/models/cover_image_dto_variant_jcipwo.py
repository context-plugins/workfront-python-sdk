from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoverImageDtoVariantJcipwo(SdkBaseModel):
    """Cover image information for the record"""

    url: Optional[str] = UNSET
    """URL of the cover image"""

    position: Optional[int] = UNSET
    """Vertical position of the cover image"""


class CoverImageDtoVariantJcipwoDict(TypedDict):
    url: NotRequired[str]
    position: NotRequired[int]
