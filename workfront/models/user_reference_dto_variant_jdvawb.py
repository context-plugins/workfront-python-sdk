from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserReferenceDtoVariantJdvawb(SdkBaseModel):
    """User who created this entity"""

    id: Optional[str] = UNSET
    """Unique identifier of the user"""

    name: Optional[str] = UNSET
    """Display name of the user"""


class UserReferenceDtoVariantJdvawbDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
