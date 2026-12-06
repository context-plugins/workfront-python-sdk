from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_member_grant_dto import RoleMemberGrantDtoOrStr
from .enums.subject_type import SubjectTypeOrStr


class MemberGrantDto(SdkBaseModel):
    """A subject and role to grant or update on a resource"""

    subject_id: str = Field(alias="subjectId")
    """ID of the user, group, team, role, or company"""

    subject_type: SubjectTypeOrStr = Field(alias="subjectType")
    """Type of the subject"""

    role: RoleMemberGrantDtoOrStr
    """Role to assign to the subject"""


class MemberGrantDtoDict(TypedDict):
    subject_id: str
    subject_type: SubjectTypeOrStr
    role: RoleMemberGrantDtoOrStr
