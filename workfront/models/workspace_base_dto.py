from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_type_section_dto2 import RecordTypeSectionDto2, RecordTypeSectionDto2Dict
from .user_reference_dto_workspace_base_dto import (
    UserReferenceDtoWorkspaceBaseDto,
    UserReferenceDtoWorkspaceBaseDtoDict,
)
from .user_reference_dto_workspace_base_dto_variant_jdvawb import (
    UserReferenceDtoWorkspaceBaseDtoVariantJdvawb,
    UserReferenceDtoWorkspaceBaseDtoVariantJdvawbDict,
)


class WorkspaceBaseDto(SdkBaseModel):
    """Base class for Workspace DTOs containing common workspace properties"""

    id: Optional[str] = UNSET
    """Unique identifier of the entity"""

    created_by: Optional[UserReferenceDtoWorkspaceBaseDtoVariantJdvawb] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDtoWorkspaceBaseDto] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    alias: Optional[str] = UNSET
    """Unique alias identifier for the workspace"""

    name: Optional[str] = UNSET
    """Display name of the workspace. Maximum 256 characters; cannot be blank."""

    description: Optional[str] = UNSET
    """Description of the workspace purpose and content. Maximum 1024 characters."""

    color: Optional[str] = UNSET
    """Color theme for the workspace"""

    icon: Optional[str] = UNSET
    """Icon identifier for the workspace"""

    owner_id: Optional[str] = Field(default=UNSET, alias="ownerId")
    """User ID of the workspace owner"""

    record_type_sections: Optional[list[RecordTypeSectionDto2]] = Field(default=UNSET, alias="recordTypeSections")
    """List of record type sections for organizing record types"""


class WorkspaceBaseDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDtoWorkspaceBaseDtoVariantJdvawbDict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDtoWorkspaceBaseDtoDict]
    updated_at: NotRequired[str]
    alias: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    color: NotRequired[str]
    icon: NotRequired[str]
    owner_id: NotRequired[str]
    record_type_sections: NotRequired[list[RecordTypeSectionDto2Dict]]
