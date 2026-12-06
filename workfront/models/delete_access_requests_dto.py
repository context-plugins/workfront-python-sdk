from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAccessRequestsDto(SdkBaseModel):
    """Request body for dismissing access requests"""

    request_ids: list[str] = Field(alias="requestIds")
    """IDs of access requests to dismiss"""


class DeleteAccessRequestsDtoDict(TypedDict):
    request_ids: list[str]
