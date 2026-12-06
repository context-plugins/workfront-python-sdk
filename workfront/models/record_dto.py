from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cover_image import CoverImage, CoverImageDict
from .record_external_options import RecordExternalOptions, RecordExternalOptionsDict


class RecordDto(SdkBaseModel):
    id: Optional[str] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    ims_org_id: Optional[str] = Field(default=UNSET, alias="imsOrgId")
    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    data: Optional[dict[str, dict[str, Any]]] = UNSET
    record_external_options: Optional[RecordExternalOptions] = Field(default=UNSET, alias="recordExternalOptions")
    thumbnail_url: Optional[str] = Field(default=UNSET, alias="thumbnailUrl")
    cover_image: Optional[CoverImage] = Field(default=UNSET, alias="coverImage")


class RecordDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    updated_by: NotRequired[str]
    updated_at: NotRequired[str]
    customer_id: NotRequired[str]
    ims_org_id: NotRequired[str]
    record_type_id: NotRequired[str]
    data: NotRequired[dict[str, dict[str, Any]]]
    record_external_options: NotRequired[RecordExternalOptionsDict]
    thumbnail_url: NotRequired[str]
    cover_image: NotRequired[CoverImageDict]
