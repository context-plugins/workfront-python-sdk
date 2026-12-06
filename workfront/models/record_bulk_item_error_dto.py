from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordBulkItemErrorDto(SdkBaseModel):
    """Per-item error detail in a bulk record operation response."""

    code: Optional[str] = UNSET
    """Machine-readable error code."""

    message: Optional[str] = UNSET
    """Human-readable explanation of this specific item failure."""

    details: Optional[dict[str, Any]] = UNSET
    """Optional structured context for this item failure."""


class RecordBulkItemErrorDtoDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[dict[str, Any]]
