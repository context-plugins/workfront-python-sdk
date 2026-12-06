from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wildcard import WildcardOrStr
from .member_grant_dto import MemberGrantDto, MemberGrantDtoDict
from .member_revoke_dto import MemberRevokeDto, MemberRevokeDtoDict


class UpdateMembersRequestDto(SdkBaseModel):
    """Bulk grant, update, and revoke operations for resource members"""

    grant: Optional[list[MemberGrantDto]] = UNSET
    """Members to grant new access to"""

    update: Optional[list[MemberGrantDto]] = UNSET
    """Members whose existing role should be changed"""

    revoke: Optional[list[MemberRevokeDto]] = UNSET
    """Members to revoke all access from"""

    inherit_view_only: Optional[bool] = Field(default=UNSET, alias="inheritViewOnly")
    """Set inheritance for a record-type (true=inherited, false=view-only). Only valid for record-types."""

    wildcard: Optional[WildcardOrStr] = UNSET
    """Set wildcard access mode for a record. Only valid for records."""


class UpdateMembersRequestDtoDict(TypedDict):
    grant: NotRequired[list[MemberGrantDtoDict]]
    update: NotRequired[list[MemberGrantDtoDict]]
    revoke: NotRequired[list[MemberRevokeDtoDict]]
    inherit_view_only: NotRequired[bool]
    wildcard: NotRequired[WildcardOrStr]
