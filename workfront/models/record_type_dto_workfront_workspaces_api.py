from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr
from .field_dto_workfront_workspaces_api import FieldDtoWorkfrontWorkspacesApi, FieldDtoWorkfrontWorkspacesApiDict
from .record_type_external_options_dto import RecordTypeExternalOptionsDto, RecordTypeExternalOptionsDtoDict


class RecordTypeDtoWorkfrontWorkspacesApi(SdkBaseModel):
    id: Optional[str] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    ims_org_id: Optional[str] = Field(default=UNSET, alias="imsOrgId")
    alias: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    permission: Optional[PermissionOrStr] = UNSET
    primary_field_id: Optional[str] = Field(default=UNSET, alias="primaryFieldId")
    icon: Optional[str] = UNSET
    description: Optional[str] = UNSET
    color: Optional[str] = UNSET
    fields: Optional[list[FieldDtoWorkfrontWorkspacesApi]] = UNSET
    is_external: Optional[bool] = Field(default=UNSET, alias="isExternal")
    external_options: Optional[RecordTypeExternalOptionsDto] = Field(default=UNSET, alias="externalOptions")


class RecordTypeDtoWorkfrontWorkspacesApiDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    updated_by: NotRequired[str]
    updated_at: NotRequired[str]
    customer_id: NotRequired[str]
    ims_org_id: NotRequired[str]
    alias: NotRequired[str]
    display_name: NotRequired[str]
    permission: NotRequired[PermissionOrStr]
    primary_field_id: NotRequired[str]
    icon: NotRequired[str]
    description: NotRequired[str]
    color: NotRequired[str]
    fields: NotRequired[list[FieldDtoWorkfrontWorkspacesApiDict]]
    is_external: NotRequired[bool]
    external_options: NotRequired[RecordTypeExternalOptionsDtoDict]
