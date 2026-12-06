from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAccessRequestDto(SdkBaseModel):
    """Request body for creating an access request"""

    message: Optional[str] = UNSET
    """Optional message to include with the access request"""


class CreateAccessRequestDtoDict(TypedDict):
    message: NotRequired[str]
