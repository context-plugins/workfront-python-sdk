from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserReferenceDto(SdkBaseModel):
    """Reference to a user with identifier and display name"""

    id: Optional[str] = UNSET
    """Unique identifier of the user"""

    name: Optional[str] = UNSET
    """Display name of the user"""


class UserReferenceDtoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
