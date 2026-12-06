from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_reference_external_options_dto_field_reference_options_dto import (
    FieldReferenceExternalOptionsDtoFieldReferenceOptionsDto,
    FieldReferenceExternalOptionsDtoFieldReferenceOptionsDtoDict,
)
from .field_reference_lookup_field_dto import FieldReferenceLookupFieldDto, FieldReferenceLookupFieldDtoDict

if TYPE_CHECKING:
    from .field_dto_field_reference_options_dto import (
        FieldDtoFieldReferenceOptionsDto,
        FieldDtoFieldReferenceOptionsDtoDict,
    )


class FieldReferenceOptionsDto(SdkBaseModel):
    """Reference field options"""

    multiple: Optional[bool] = UNSET
    """Whether multiple records can be selected"""

    show_thumbnail: Optional[bool] = Field(default=UNSET, alias="showThumbnail")
    """Whether to show thumbnail"""

    show_title: Optional[bool] = Field(default=UNSET, alias="showTitle")
    """Whether to show title"""

    show_color: Optional[bool] = Field(default=UNSET, alias="showColor")
    """Whether to show color"""

    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    """Referenced record type ID"""

    is_external: Optional[bool] = Field(default=UNSET, alias="isExternal")
    """Whether the reference is external"""

    create_back_reference: Optional[bool] = Field(default=UNSET, alias="createBackReference")
    """Whether to create a back reference"""

    back_field: Optional[FieldDtoFieldReferenceOptionsDto] = Field(default=UNSET, alias="backField")
    """Back reference field"""

    external_options: Optional[FieldReferenceExternalOptionsDtoFieldReferenceOptionsDto] = Field(
        default=UNSET, alias="externalOptions"
    )
    """External options for external references"""

    filters: Optional[dict[str, Any]] = UNSET
    """Filters for the reference field"""

    lookup_fields: Optional[list[FieldReferenceLookupFieldDto]] = Field(default=UNSET, alias="lookupFields")
    """Lookup fields for the reference"""

    scope_workspace_ids: Optional[list[str]] = Field(default=UNSET, alias="scopeWorkspaceIds")
    """Scope workspace IDs for global record types"""

    global_record_type_workspace_field_id: Optional[str] = Field(
        default=UNSET, alias="globalRecordTypeWorkspaceFieldId"
    )
    """Global record type workspace field ID"""


class FieldReferenceOptionsDtoDict(TypedDict):
    multiple: NotRequired[bool]
    show_thumbnail: NotRequired[bool]
    show_title: NotRequired[bool]
    show_color: NotRequired[bool]
    record_type_id: NotRequired[str]
    is_external: NotRequired[bool]
    create_back_reference: NotRequired[bool]
    back_field: NotRequired[FieldDtoFieldReferenceOptionsDtoDict]
    external_options: NotRequired[FieldReferenceExternalOptionsDtoFieldReferenceOptionsDtoDict]
    filters: NotRequired[dict[str, Any]]
    lookup_fields: NotRequired[list[FieldReferenceLookupFieldDtoDict]]
    scope_workspace_ids: NotRequired[list[str]]
    global_record_type_workspace_field_id: NotRequired[str]
