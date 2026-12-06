from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_workfront_record_types_api import TypeWorkfrontRecordTypesApiOrStr


class AuthzSubjectDtoV2(SdkBaseModel):
    """Authorization subject reference (user, group, team, etc.)"""

    type_: Optional[TypeWorkfrontRecordTypesApiOrStr] = Field(default=UNSET, alias="type")
    """Type of the authorization subject"""

    id: Optional[str] = UNSET
    """ID of the authorization subject"""


class AuthzSubjectDtoV2Dict(TypedDict):
    type_: NotRequired[TypeWorkfrontRecordTypesApiOrStr]
    id: NotRequired[str]
