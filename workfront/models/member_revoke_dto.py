from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.subject_type import SubjectTypeOrStr


class MemberRevokeDto(SdkBaseModel):
    """A subject to revoke permissions from"""

    subject_id: str = Field(alias="subjectId")
    """ID of the subject to revoke access from"""

    subject_type: SubjectTypeOrStr = Field(alias="subjectType")
    """Type of the subject"""


class MemberRevokeDtoDict(TypedDict):
    subject_id: str
    subject_type: SubjectTypeOrStr
