from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_permission_subject_dto import TypePermissionSubjectDtoOrStr


class PermissionSubjectDto(SdkBaseModel):
    """A subject (user/group/team/role/company) granted explicit edit access in a RESTRICTED rule"""

    id: str
    """Identifier of the subject"""

    type_: TypePermissionSubjectDtoOrStr = Field(alias="type")
    """Type of the subject"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the subject, resolved from Redrock at read time"""


class PermissionSubjectDtoDict(TypedDict):
    id: str
    type_: TypePermissionSubjectDtoOrStr
    display_name: NotRequired[str]
