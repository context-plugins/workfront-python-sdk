from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_snapshot_dto_cell_value_dto import FieldSnapshotDtoCellValueDto, FieldSnapshotDtoCellValueDtoDict


class CellValueDtoHistoryEntryDtoVariantSkothl(SdkBaseModel):
    """Field state after the change"""

    value: Optional[Any] = UNSET
    """The stored value of the field at the time of the change"""

    field_snapshot: Optional[FieldSnapshotDtoCellValueDto] = Field(default=UNSET, alias="fieldSnapshot")
    """Snapshot of the field metadata at the time of the change"""


class CellValueDtoHistoryEntryDtoVariantSkothlDict(TypedDict):
    value: NotRequired[Any]
    field_snapshot: NotRequired[FieldSnapshotDtoCellValueDtoDict]
