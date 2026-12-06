from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info_cursor_response_view_dto import CursorInfoCursorResponseViewDto, CursorInfoCursorResponseViewDtoDict
from .view_dto import ViewDto, ViewDtoDict


class CursorResponseViewDto(SdkBaseModel):
    """Cursor-paginated list of views"""

    content: Optional[list[ViewDto]] = UNSET
    """List of views in the current page"""

    cursor: Optional[CursorInfoCursorResponseViewDto] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseViewDtoDict(TypedDict):
    content: NotRequired[list[ViewDtoDict]]
    cursor: NotRequired[CursorInfoCursorResponseViewDtoDict]
