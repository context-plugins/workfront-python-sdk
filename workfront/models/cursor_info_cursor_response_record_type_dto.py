from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CursorInfoCursorResponseRecordTypeDto(SdkBaseModel):
    """Cursor metadata for fetching subsequent pages"""

    next_cursor: Optional[str] = Field(default=UNSET, alias="nextCursor")
    """Opaque cursor for fetching the next page. Absent when there are no more pages."""

    has_more: Optional[bool] = Field(default=UNSET, alias="hasMore")
    """Whether more items exist beyond this page"""


class CursorInfoCursorResponseRecordTypeDtoDict(TypedDict):
    next_cursor: NotRequired[str]
    has_more: NotRequired[bool]
