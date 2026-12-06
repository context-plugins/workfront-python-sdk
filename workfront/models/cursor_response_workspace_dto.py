from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info_cursor_response_workspace_dto import (
    CursorInfoCursorResponseWorkspaceDto,
    CursorInfoCursorResponseWorkspaceDtoDict,
)
from .workspace_base_dto import WorkspaceBaseDto, WorkspaceBaseDtoDict


class CursorResponseWorkspaceDto(SdkBaseModel):
    """Cursor-paginated list of workspaces"""

    content: Optional[list[WorkspaceBaseDto]] = UNSET
    """List of workspaces in the current page"""

    cursor: Optional[CursorInfoCursorResponseWorkspaceDto] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseWorkspaceDtoDict(TypedDict):
    content: NotRequired[list[WorkspaceBaseDtoDict]]
    cursor: NotRequired[CursorInfoCursorResponseWorkspaceDtoDict]
