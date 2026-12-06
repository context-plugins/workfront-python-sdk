from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserReferenceDtoWorkspaceBaseDto(SdkBaseModel):
    """User who last updated this entity"""

    id: Optional[str] = UNSET
    """Unique identifier of the user"""

    name: Optional[str] = UNSET
    """Display name of the user"""


class UserReferenceDtoWorkspaceBaseDtoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
