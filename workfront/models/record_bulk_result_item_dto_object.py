from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .record_bulk_item_error_dto_record_bulk_result_item_dto_object import (
    RecordBulkItemErrorDtoRecordBulkResultItemDtoObject,
    RecordBulkItemErrorDtoRecordBulkResultItemDtoObjectDict,
)
from .record_dto2_record_bulk_result_item_dto_object import (
    RecordDto2RecordBulkResultItemDtoObject,
    RecordDto2RecordBulkResultItemDtoObjectDict,
)


class RecordBulkResultItemDtoObject(SdkBaseModel):
    """Result for one input item in a bulk record operation."""

    request_index: Optional[int] = Field(default=UNSET, alias="requestIndex")
    """Zero-based index of the input item."""

    id: Optional[str] = UNSET
    """Record ID for this item when available."""

    status: Optional[StatusOrStr] = UNSET
    """Per-item operation status."""

    error: Optional[RecordBulkItemErrorDtoRecordBulkResultItemDtoObject] = UNSET
    """Error payload. Present only when status is error."""

    record: Optional[RecordDto2RecordBulkResultItemDtoObject] = UNSET
    """Record payload. Present on successful create, update, and patch items."""


class RecordBulkResultItemDtoObjectDict(TypedDict):
    request_index: NotRequired[int]
    id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    error: NotRequired[RecordBulkItemErrorDtoRecordBulkResultItemDtoObjectDict]
    record: NotRequired[RecordDto2RecordBulkResultItemDtoObjectDict]
