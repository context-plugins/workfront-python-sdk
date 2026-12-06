from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_dto import RecordDto, RecordDtoDict
from .record_group_dto import RecordGroupDto, RecordGroupDtoDict


class GroupedRecordsDto(SdkBaseModel):
    records: Optional[list[RecordDto]] = UNSET
    groups: Optional[list[RecordGroupDto]] = UNSET
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")


class GroupedRecordsDtoDict(TypedDict):
    records: NotRequired[list[RecordDtoDict]]
    groups: NotRequired[list[RecordGroupDtoDict]]
    total_count: NotRequired[int]
