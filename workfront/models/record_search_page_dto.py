from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .page_record_dto_record_search_page_dto import (
    PageRecordDtoRecordSearchPageDto,
    PageRecordDtoRecordSearchPageDtoDict,
)
from .record_group_dto2 import RecordGroupDto2, RecordGroupDto2Dict


class RecordSearchPageDto(SdkBaseModel):
    """Paginated search response containing records and groups"""

    records: Optional[PageRecordDtoRecordSearchPageDto] = UNSET
    """Paginated records matching the search criteria"""

    groups: Optional[list[RecordGroupDto2]] = UNSET
    """List of record groups (if grouping was requested)"""


class RecordSearchPageDtoDict(TypedDict):
    records: NotRequired[PageRecordDtoRecordSearchPageDtoDict]
    groups: NotRequired[list[RecordGroupDto2Dict]]
