from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authz_subject_dto_v2 import AuthzSubjectDtoV2, AuthzSubjectDtoV2Dict
from .record_type_external_options_dto2 import RecordTypeExternalOptionsDto2, RecordTypeExternalOptionsDto2Dict
from .record_type_permission_settings_dto_variant_znhpzr import (
    RecordTypePermissionSettingsDtoVariantZnhpzr,
    RecordTypePermissionSettingsDtoVariantZnhpzrDict,
)
from .user_reference_dto_variant_jdvawb import UserReferenceDtoVariantJdvawb, UserReferenceDtoVariantJdvawbDict
from .user_reference_dto_variant_tbjfnl import UserReferenceDtoVariantTbjfnl, UserReferenceDtoVariantTbjfnlDict


class RecordTypeDto2(SdkBaseModel):
    """Complete record type data including linkability settings and external options"""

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

    external_options: Optional[RecordTypeExternalOptionsDto2] = Field(default=UNSET, alias="externalOptions")
    """External options for external record types"""

    linkable_with_all_workspaces: Optional[bool] = Field(default=UNSET, alias="linkableWithAllWorkspaces")
    """Indicates if this record type can be linked with all workspaces"""

    linkable_with_workspace_ids: Optional[list[str]] = Field(default=UNSET, alias="linkableWithWorkspaceIds")
    """List of workspace IDs that this record type can be linked with"""

    global_record_type_workspace_field_id: Optional[str] = Field(
        default=UNSET, alias="globalRecordTypeWorkspaceFieldId"
    )
    """ID of the global record type workspace field"""

    is_global: Optional[bool] = Field(default=UNSET, alias="isGlobal")
    """Indicates if this is a global record type"""

    authorized_to_create_dynamic_record_type: Optional[list[AuthzSubjectDtoV2]] = Field(
        default=UNSET, alias="authorizedToCreateDynamicRecordType"
    )
    """List of subjects authorized to create dynamic record types from this global record type"""

    primary_workspace_id: Optional[str] = Field(default=UNSET, alias="primaryWorkspaceId")
    """ID of the workspace where this global record type was originally created"""

    dynamic_workspace_ids: Optional[list[str]] = Field(default=UNSET, alias="dynamicWorkspaceIds")
    """List of workspace IDs that use this global record type dynamically"""


class RecordTypeDto2Dict(TypedDict):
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
    external_options: NotRequired[RecordTypeExternalOptionsDto2Dict]
    linkable_with_all_workspaces: NotRequired[bool]
    linkable_with_workspace_ids: NotRequired[list[str]]
    global_record_type_workspace_field_id: NotRequired[str]
    is_global: NotRequired[bool]
    authorized_to_create_dynamic_record_type: NotRequired[list[AuthzSubjectDtoV2Dict]]
    primary_workspace_id: NotRequired[str]
    dynamic_workspace_ids: NotRequired[list[str]]
