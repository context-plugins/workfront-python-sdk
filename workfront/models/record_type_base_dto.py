from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_type_permission_settings_dto_variant_znhpzr import (
    RecordTypePermissionSettingsDtoVariantZnhpzr,
    RecordTypePermissionSettingsDtoVariantZnhpzrDict,
)
from .user_reference_dto_variant_jdvawb import UserReferenceDtoVariantJdvawb, UserReferenceDtoVariantJdvawbDict
from .user_reference_dto_variant_tbjfnl import UserReferenceDtoVariantTbjfnl, UserReferenceDtoVariantTbjfnlDict


class RecordTypeBaseDto(SdkBaseModel):
    """Base record type data containing common record type properties"""

    id: Optional[str] = UNSET
    """Unique identifier of the entity"""

    created_by: Optional[UserReferenceDtoVariantJdvawb] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDtoVariantTbjfnl] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    alias: Optional[str] = UNSET
    """Unique alias identifier for the record type"""

    display_name: str = Field(alias="displayName")
    """Display name of the record type. Maximum 255 characters; cannot be blank."""

    description: Optional[str] = UNSET
    """Description of the record type purpose. Maximum 1024 characters."""

    primary_field_id: Optional[str] = Field(default=UNSET, alias="primaryFieldId")
    """ID of the primary field for this record type"""

    icon: Optional[str] = UNSET
    """Icon identifier for the record type"""

    color: Optional[str] = UNSET
    """Color theme for the record type"""

    is_external: Optional[bool] = Field(default=UNSET, alias="isExternal")
    """Indicates if this is an external record type"""

    source_record_type_id: Optional[str] = Field(default=UNSET, alias="sourceRecordTypeId")
    """ID of an existing global record type to attach to the workspace (used only on create). When provided, the record
    type is not created but attached as a dynamic usage."""

    permission_settings: Optional[RecordTypePermissionSettingsDtoVariantZnhpzr] = Field(
        default=UNSET, alias="permissionSettings"
    )
    """Default record-level permission rule for this record type. On read, the resolved rule for the current workspace
    context (defaulted to OPEN when never configured); omitted when the default-record-permissions feature is disabled.
    On PATCH/PUT, set this to configure the rule — for global record types it applies to the workspace given by the
    scopeWorkspaceId query param (defaulting to the primary workspace)."""


class RecordTypeBaseDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDtoVariantJdvawbDict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDtoVariantTbjfnlDict]
    updated_at: NotRequired[str]
    alias: NotRequired[str]
    display_name: str
    description: NotRequired[str]
    primary_field_id: NotRequired[str]
    icon: NotRequired[str]
    color: NotRequired[str]
    is_external: NotRequired[bool]
    source_record_type_id: NotRequired[str]
    permission_settings: NotRequired[RecordTypePermissionSettingsDtoVariantZnhpzrDict]
