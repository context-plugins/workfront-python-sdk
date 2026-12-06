from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .requester_dto_access_request_dto import RequesterDtoAccessRequestDto, RequesterDtoAccessRequestDtoDict


class AccessRequestDto(SdkBaseModel):
    """A pending access request for a resource"""

    id: Optional[str] = UNSET
    """Unique identifier of the access request"""

    message: Optional[str] = UNSET
    """Optional message from the requester"""

    requester: Optional[RequesterDtoAccessRequestDto] = UNSET
    """User who submitted the request"""


class AccessRequestDtoDict(TypedDict):
    id: NotRequired[str]
    message: NotRequired[str]
    requester: NotRequired[RequesterDtoAccessRequestDtoDict]
