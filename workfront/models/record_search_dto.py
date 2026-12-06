from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_sorting import RecordSorting, RecordSortingDict


class RecordSearchDto(SdkBaseModel):
    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    record_type_alias: Optional[str] = Field(default=UNSET, alias="recordTypeAlias")
    filters: Optional[dict[str, Any]] = UNSET
    grouping_field_ids: Optional[list[str]] = Field(default=UNSET, alias="groupingFieldIds")
    sorting: Optional[list[RecordSorting]] = UNSET
    offset: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    row_order_view_id: Optional[str] = Field(default=UNSET, alias="rowOrderViewId")


class RecordSearchDtoDict(TypedDict):
    record_type_id: NotRequired[str]
    record_type_alias: NotRequired[str]
    filters: NotRequired[dict[str, Any]]
    grouping_field_ids: NotRequired[list[str]]
    sorting: NotRequired[list[RecordSortingDict]]
    offset: NotRequired[int]
    limit: NotRequired[int]
    row_order_view_id: NotRequired[str]
