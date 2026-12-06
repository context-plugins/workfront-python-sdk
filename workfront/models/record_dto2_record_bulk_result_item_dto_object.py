from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cover_image_dto_variant_jcipwo import CoverImageDtoVariantJcipwo, CoverImageDtoVariantJcipwoDict
from .user_reference_dto_variant_jdvawb import UserReferenceDtoVariantJdvawb, UserReferenceDtoVariantJdvawbDict
from .user_reference_dto_variant_tbjfnl import UserReferenceDtoVariantTbjfnl, UserReferenceDtoVariantTbjfnlDict


class RecordDto2RecordBulkResultItemDtoObject(SdkBaseModel):
    """Record payload. Present on successful create, update, and patch items."""

    id: Optional[str] = UNSET
    """Unique identifier of the record"""

    created_by: Optional[UserReferenceDtoVariantJdvawb] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDtoVariantTbjfnl] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    """ID of the record type this record belongs to"""

    data: Optional[dict[str, Any]] = UNSET
    """Field data for the record as key-value pairs where keys are field IDs"""

    thumbnail_url: Optional[str] = Field(default=UNSET, alias="thumbnailUrl")
    """URL of the record thumbnail image"""

    cover_image: Optional[CoverImageDtoVariantJcipwo] = Field(default=UNSET, alias="coverImage")
    """Cover image information for the record"""

    record_type_alias: Optional[str] = Field(default=UNSET, alias="recordTypeAlias")
    """Alias of the record type (only populated when aliased=true)"""


class RecordDto2RecordBulkResultItemDtoObjectDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDtoVariantJdvawbDict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDtoVariantTbjfnlDict]
    updated_at: NotRequired[str]
    record_type_id: NotRequired[str]
    data: NotRequired[dict[str, Any]]
    thumbnail_url: NotRequired[str]
    cover_image: NotRequired[CoverImageDtoVariantJcipwoDict]
    record_type_alias: NotRequired[str]
