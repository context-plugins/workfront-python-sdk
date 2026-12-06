from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordBulkItemErrorDtoRecordBulkResultItemDtoObject(SdkBaseModel):
    """Error payload. Present only when status is error."""

    code: Optional[str] = UNSET
    """Machine-readable error code."""

    message: Optional[str] = UNSET
    """Human-readable explanation of this specific item failure."""

    details: Optional[dict[str, Any]] = UNSET
    """Optional structured context for this item failure."""


class RecordBulkItemErrorDtoRecordBulkResultItemDtoObjectDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    details: NotRequired[dict[str, Any]]
