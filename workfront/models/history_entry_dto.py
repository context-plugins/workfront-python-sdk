from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cell_value_dto_history_entry_dto import CellValueDtoHistoryEntryDto, CellValueDtoHistoryEntryDtoDict
from .cell_value_dto_history_entry_dto_variant_skothl import (
    CellValueDtoHistoryEntryDtoVariantSkothl,
    CellValueDtoHistoryEntryDtoVariantSkothlDict,
)


class HistoryEntryDto(SdkBaseModel):
    """A single record field change event"""

    id: Optional[str] = UNSET
    """Unique identifier of this history entry"""

    record_id: Optional[str] = Field(default=UNSET, alias="recordId")
    """ID of the record this change belongs to"""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """ID of the user who made the change"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """ISO-8601 timestamp of when the change occurred"""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """ID of the field that changed"""

    before: Optional[CellValueDtoHistoryEntryDto] = UNSET
    """Field state before the change"""

    after: Optional[CellValueDtoHistoryEntryDtoVariantSkothl] = UNSET
    """Field state after the change"""


class HistoryEntryDtoDict(TypedDict):
    id: NotRequired[str]
    record_id: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    field_id: NotRequired[str]
    before: NotRequired[CellValueDtoHistoryEntryDtoDict]
    after: NotRequired[CellValueDtoHistoryEntryDtoVariantSkothlDict]
