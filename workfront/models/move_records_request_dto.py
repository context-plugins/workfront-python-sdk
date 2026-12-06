from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MoveRecordsRequestDto(SdkBaseModel):
    """Move request specifying which records to move and where"""

    record_ids: list[str] = Field(alias="recordIds")
    """IDs of the records to move, in the order they should appear at the destination."""

    put_after_record_id: Optional[str] = Field(default=UNSET, alias="putAfterRecordId")
    """Place the moved records immediately AFTER this record. Mutually exclusive with putBeforeRecordId."""

    put_before_record_id: Optional[str] = Field(default=UNSET, alias="putBeforeRecordId")
    """Place the moved records immediately BEFORE this record. Mutually exclusive with putAfterRecordId."""


class MoveRecordsRequestDtoDict(TypedDict):
    record_ids: list[str]
    put_after_record_id: NotRequired[str]
    put_before_record_id: NotRequired[str]
