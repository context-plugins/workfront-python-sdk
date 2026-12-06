from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordBulkRequestErrorDto(SdkBaseModel):
    """Request-level error affecting multiple items in a bulk operation."""

    code: Optional[str] = UNSET
    """Machine-readable error code."""

    message: Optional[str] = UNSET
    """Human-readable description of the request-level error."""

    affected_ids: Optional[list[str]] = Field(default=UNSET, alias="affectedIds")
    """IDs of the items affected by this request-level error."""


class RecordBulkRequestErrorDtoDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    affected_ids: NotRequired[list[str]]
