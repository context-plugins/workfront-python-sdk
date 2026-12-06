from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role import RoleOrStr
from .enums.subject_type import SubjectTypeOrStr


class MemberPermissionDto(SdkBaseModel):
    """A subject (user, group, team, role, or company) with a role on a resource"""

    subject_id: Optional[str] = Field(default=UNSET, alias="subjectId")
    """ID of the subject"""

    subject_type: Optional[SubjectTypeOrStr] = Field(default=UNSET, alias="subjectType")
    """Type of the subject"""

    name: Optional[str] = UNSET
    """Display name of the subject"""

    avatar_url: Optional[str] = Field(default=UNSET, alias="avatarUrl")
    """Avatar URL of the subject, if available"""

    role: Optional[RoleOrStr] = UNSET
    """Role of the subject on this resource"""


class MemberPermissionDtoDict(TypedDict):
    subject_id: NotRequired[str]
    subject_type: NotRequired[SubjectTypeOrStr]
    name: NotRequired[str]
    avatar_url: NotRequired[str]
    role: NotRequired[RoleOrStr]
