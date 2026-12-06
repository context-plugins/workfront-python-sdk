from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr
from .workspace_dto import WorkspaceDto, WorkspaceDtoDict


class WorkspaceListDto(SdkBaseModel):
    workspaces: Optional[list[WorkspaceDto]] = UNSET
    permission: Optional[PermissionOrStr] = UNSET


class WorkspaceListDtoDict(TypedDict):
    workspaces: NotRequired[list[WorkspaceDtoDict]]
    permission: NotRequired[PermissionOrStr]
