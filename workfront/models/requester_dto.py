from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequesterDto(SdkBaseModel):
    """The user who submitted an access request"""

    id: Optional[str] = UNSET
    """User's external identifier"""

    name: Optional[str] = UNSET
    """User's display name"""

    email: Optional[str] = UNSET
    """User's email address"""


class RequesterDtoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    email: NotRequired[str]
