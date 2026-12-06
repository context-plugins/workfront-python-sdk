from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .field_attachment_options_dto import FieldAttachmentOptionsDto, FieldAttachmentOptionsDtoDict
from .field_date_options_dto import FieldDateOptionsDto, FieldDateOptionsDtoDict
from .field_dto_field_dto_field_reference_options_dto import (
    FieldDtoFieldDtoFieldReferenceOptionsDto,
    FieldDtoFieldDtoFieldReferenceOptionsDtoDict,
)
from .field_formula_options_dto import FieldFormulaOptionsDto, FieldFormulaOptionsDtoDict
from .field_lookup_options_dto import FieldLookupOptionsDto, FieldLookupOptionsDtoDict
from .field_metadata_dto import FieldMetadataDto, FieldMetadataDtoDict
from .field_number_options_dto import FieldNumberOptionsDto, FieldNumberOptionsDtoDict
from .field_option_dto import FieldOptionDto, FieldOptionDtoDict
from .field_reference_options_dto import FieldReferenceOptionsDto, FieldReferenceOptionsDtoDict
from .field_user_options_dto import FieldUserOptionsDto, FieldUserOptionsDtoDict
from .user_reference_dto_field_dto import UserReferenceDtoFieldDto, UserReferenceDtoFieldDtoDict
from .user_reference_dto_variant_jdvawb import UserReferenceDtoVariantJdvawb, UserReferenceDtoVariantJdvawbDict


class FieldDtoFieldReferenceOptionsDto(SdkBaseModel):
    """Back reference field"""

    id: Optional[str] = UNSET
    """Unique identifier of the field"""

    created_by: Optional[UserReferenceDtoVariantJdvawb] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDtoFieldDto] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    alias: Optional[str] = UNSET
    """Unique alias identifier for the field"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the field. Maximum 256 characters; must be unique within the parent record type."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Type of the field. Subject to per-record-type quotas: max 20 PARAGRAPH (long text), max 20 FORMULA, max 30
    REFERENCE."""

    description: Optional[str] = UNSET
    """Description of the field. Maximum 512 characters."""

    linked_field: Optional[FieldDtoFieldDtoFieldReferenceOptionsDto] = Field(default=UNSET, alias="linkedField")
    """Linked field for reference and lookup fields"""

    options: Optional[list[FieldOptionDto]] = UNSET
    """Field options for single-select and multi-select fields"""

    default_options: Optional[list[str]] = Field(default=UNSET, alias="defaultOptions")
    """Default options for single-select and multi-select fields"""

    date_options: Optional[FieldDateOptionsDto] = Field(default=UNSET, alias="dateOptions")
    """Date field options"""

    number_options: Optional[FieldNumberOptionsDto] = Field(default=UNSET, alias="numberOptions")
    """Number field options for number, percentage, and currency fields"""

    reference_options: Optional[FieldReferenceOptionsDto] = Field(default=UNSET, alias="referenceOptions")
    """Reference field options"""

    lookup_options: Optional[FieldLookupOptionsDto] = Field(default=UNSET, alias="lookupOptions")
    """Lookup field options"""

    formula_options: Optional[FieldFormulaOptionsDto] = Field(default=UNSET, alias="formulaOptions")
    """Formula field options"""

    user_options: Optional[FieldUserOptionsDto] = Field(default=UNSET, alias="userOptions")
    """User field options"""

    default_users: Optional[list[str]] = Field(default=UNSET, alias="defaultUsers")
    """Default user option"""

    attachment_options: Optional[FieldAttachmentOptionsDto] = Field(default=UNSET, alias="attachmentOptions")
    """Attachment field options"""

    has_error: Optional[bool] = Field(default=UNSET, alias="hasError")
    """Indicates if the field has an error"""

    is_html_native: Optional[bool] = Field(default=UNSET, alias="isHtmlNative")
    """Indicates if the long text field is HTML native"""

    metadata: Optional[FieldMetadataDto] = UNSET
    """Field metadata"""


class FieldDtoFieldReferenceOptionsDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDtoVariantJdvawbDict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDtoFieldDtoDict]
    updated_at: NotRequired[str]
    alias: NotRequired[str]
    display_name: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    description: NotRequired[str]
    linked_field: NotRequired[FieldDtoFieldDtoFieldReferenceOptionsDtoDict]
    options: NotRequired[list[FieldOptionDtoDict]]
    default_options: NotRequired[list[str]]
    date_options: NotRequired[FieldDateOptionsDtoDict]
    number_options: NotRequired[FieldNumberOptionsDtoDict]
    reference_options: NotRequired[FieldReferenceOptionsDtoDict]
    lookup_options: NotRequired[FieldLookupOptionsDtoDict]
    formula_options: NotRequired[FieldFormulaOptionsDtoDict]
    user_options: NotRequired[FieldUserOptionsDtoDict]
    default_users: NotRequired[list[str]]
    attachment_options: NotRequired[FieldAttachmentOptionsDtoDict]
    has_error: NotRequired[bool]
    is_html_native: NotRequired[bool]
    metadata: NotRequired[FieldMetadataDtoDict]
