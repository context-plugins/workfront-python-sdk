from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_record_bulk_response_dto import StatusRecordBulkResponseDtoOrStr
from .record_bulk_request_error_dto import RecordBulkRequestErrorDto, RecordBulkRequestErrorDtoDict
from .record_bulk_result_item_dto_object import RecordBulkResultItemDtoObject, RecordBulkResultItemDtoObjectDict


class RecordBulkResponseDto(SdkBaseModel):
    """Response envelope for V2 bulk record operations."""

    status: Optional[StatusRecordBulkResponseDtoOrStr] = UNSET
    """Overall bulk operation status."""

    total: Optional[int] = UNSET
    """Number of input items submitted."""

    succeeded: Optional[int] = UNSET
    """Number of successful item results."""

    failed: Optional[int] = UNSET
    """Number of failed item results."""

    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """Request correlation ID for tracing and support."""

    errors: Optional[list[RecordBulkRequestErrorDto]] = UNSET
    """Request-level errors affecting multiple items."""

    results: Optional[list[RecordBulkResultItemDtoObject]] = UNSET
    """Per-item results in the same order as the input."""


class RecordBulkResponseDtoDict(TypedDict):
    status: NotRequired[StatusRecordBulkResponseDtoOrStr]
    total: NotRequired[int]
    succeeded: NotRequired[int]
    failed: NotRequired[int]
    request_id: NotRequired[str]
    errors: NotRequired[list[RecordBulkRequestErrorDtoDict]]
    results: NotRequired[list[RecordBulkResultItemDtoObjectDict]]
