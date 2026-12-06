from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_reference_external_options_dto_workfront_record_types_api import (
    FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApi,
    FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_reference_lookup_field_dto_workfront_record_types_api import (
    FieldReferenceLookupFieldDtoWorkfrontRecordTypesApi,
    FieldReferenceLookupFieldDtoWorkfrontRecordTypesApiDict,
)


class FieldReferenceOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    multiple: Optional[bool] = UNSET
    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    is_external: Optional[bool] = Field(default=UNSET, alias="isExternal")
    external_options: Optional[FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApi] = Field(
        default=UNSET, alias="externalOptions"
    )
    filters: Optional[dict[str, dict[str, Any]]] = UNSET
    lookup_fields: Optional[list[FieldReferenceLookupFieldDtoWorkfrontRecordTypesApi]] = Field(
        default=UNSET, alias="lookupFields"
    )


class FieldReferenceOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    multiple: NotRequired[bool]
    record_type_id: NotRequired[str]
    is_external: NotRequired[bool]
    external_options: NotRequired[FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApiDict]
    filters: NotRequired[dict[str, dict[str, Any]]]
    lookup_fields: NotRequired[list[FieldReferenceLookupFieldDtoWorkfrontRecordTypesApiDict]]
