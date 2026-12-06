from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info_cursor_response_record_type_dto import (
    CursorInfoCursorResponseRecordTypeDto,
    CursorInfoCursorResponseRecordTypeDtoDict,
)
from .record_type_base_dto import RecordTypeBaseDto, RecordTypeBaseDtoDict


class CursorResponseRecordTypeDto(SdkBaseModel):
    """Cursor-paginated list of record types"""

    content: Optional[list[RecordTypeBaseDto]] = UNSET
    """List of record types in the current page"""

    cursor: Optional[CursorInfoCursorResponseRecordTypeDto] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseRecordTypeDtoDict(TypedDict):
    content: NotRequired[list[RecordTypeBaseDtoDict]]
    cursor: NotRequired[CursorInfoCursorResponseRecordTypeDtoDict]
