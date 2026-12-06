from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InheritanceDto(SdkBaseModel):
    """Workspace-member inheritance setting for a record type"""

    inherited: Optional[bool] = UNSET
    """When true, workspace members inherit their workspace-level access on this record type. When false, workspace
    members are restricted to view-only."""


class InheritanceDtoDict(TypedDict):
    inherited: NotRequired[bool]
