from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_group_dto_record_search_request_dto import (
    FilterGroupDtoRecordSearchRequestDto,
    FilterGroupDtoRecordSearchRequestDtoDict,
)
from .group_dto import GroupDto, GroupDtoDict
from .sort_dto import SortDto, SortDtoDict


class RecordSearchRequestDto(SdkBaseModel):
    """Search criteria including filters, sorting, and grouping"""

    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    """ID of the record type to search within"""

    record_type_alias: Optional[str] = Field(default=UNSET, alias="recordTypeAlias")
    """Alias of the record type to search within"""

    filter: Optional[FilterGroupDtoRecordSearchRequestDto] = UNSET
    """Filter criteria using the composite filter pattern. Supports recursive AND/OR nesting with strongly-typed
    conditions."""

    sort: Optional[list[SortDto]] = UNSET
    """Sorting configuration for records"""

    group: Optional[list[GroupDto]] = UNSET
    """Grouping configuration for records"""

    scope_workspace_ids: Optional[list[str]] = Field(default=UNSET, alias="scopeWorkspaceIds")
    """List of workspace IDs to scope the search to (for global record types)"""

    global_record_type_workspace_field_id: Optional[str] = Field(
        default=UNSET, alias="globalRecordTypeWorkspaceFieldId"
    )
    """ID of the global record type workspace field (for global record types)"""


class RecordSearchRequestDtoDict(TypedDict):
    record_type_id: NotRequired[str]
    record_type_alias: NotRequired[str]
    filter: NotRequired[FilterGroupDtoRecordSearchRequestDtoDict]
    sort: NotRequired[list[SortDtoDict]]
    group: NotRequired[list[GroupDtoDict]]
    scope_workspace_ids: NotRequired[list[str]]
    global_record_type_workspace_field_id: NotRequired[str]
