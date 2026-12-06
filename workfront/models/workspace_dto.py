from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr
from .record_type_dto_workfront_workspaces_api import (
    RecordTypeDtoWorkfrontWorkspacesApi,
    RecordTypeDtoWorkfrontWorkspacesApiDict,
)
from .record_type_section_dto import RecordTypeSectionDto, RecordTypeSectionDtoDict


class WorkspaceDto(SdkBaseModel):
    id: Optional[str] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    ims_org_id: Optional[str] = Field(default=UNSET, alias="imsOrgId")
    alias: Optional[str] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    color: Optional[str] = UNSET
    permission: Optional[PermissionOrStr] = UNSET
    icon: Optional[str] = UNSET
    record_types: Optional[list[RecordTypeDtoWorkfrontWorkspacesApi]] = Field(default=UNSET, alias="recordTypes")
    record_type_sections: Optional[list[RecordTypeSectionDto]] = Field(default=UNSET, alias="recordTypeSections")


class WorkspaceDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    updated_by: NotRequired[str]
    updated_at: NotRequired[str]
    customer_id: NotRequired[str]
    ims_org_id: NotRequired[str]
    alias: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    color: NotRequired[str]
    permission: NotRequired[PermissionOrStr]
    icon: NotRequired[str]
    record_types: NotRequired[list[RecordTypeDtoWorkfrontWorkspacesApiDict]]
    record_type_sections: NotRequired[list[RecordTypeSectionDtoDict]]
