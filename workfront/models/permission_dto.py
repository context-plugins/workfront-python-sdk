from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PermissionDto(SdkBaseModel):
    """Current user's effective permissions on a resource"""

    can_view: Optional[bool] = Field(default=UNSET, alias="canView")
    """Whether the user can view this resource"""

    can_edit: Optional[bool] = Field(default=UNSET, alias="canEdit")
    """Whether the user can edit this resource"""

    can_delete: Optional[bool] = Field(default=UNSET, alias="canDelete")
    """Whether the user can delete this resource"""

    can_add: Optional[bool] = Field(default=UNSET, alias="canAdd")
    """Whether the user can add items to this resource"""


class PermissionDtoDict(TypedDict):
    can_view: NotRequired[bool]
    can_edit: NotRequired[bool]
    can_delete: NotRequired[bool]
    can_add: NotRequired[bool]
