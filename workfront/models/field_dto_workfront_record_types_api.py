from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_date_options_dto_workfront_record_types_api import (
    FieldDateOptionsDtoWorkfrontRecordTypesApi,
    FieldDateOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_formula_options_dto_workfront_record_types_api import (
    FieldFormulaOptionsDtoWorkfrontRecordTypesApi,
    FieldFormulaOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_lookup_options_dto_workfront_record_types_api import (
    FieldLookupOptionsDtoWorkfrontRecordTypesApi,
    FieldLookupOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_number_options_dto_workfront_record_types_api import (
    FieldNumberOptionsDtoWorkfrontRecordTypesApi,
    FieldNumberOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_option_dto_workfront_record_types_api import (
    FieldOptionDtoWorkfrontRecordTypesApi,
    FieldOptionDtoWorkfrontRecordTypesApiDict,
)
from .field_reference_options_dto_workfront_record_types_api import (
    FieldReferenceOptionsDtoWorkfrontRecordTypesApi,
    FieldReferenceOptionsDtoWorkfrontRecordTypesApiDict,
)
from .field_user_options_dto_workfront_record_types_api import (
    FieldUserOptionsDtoWorkfrontRecordTypesApi,
    FieldUserOptionsDtoWorkfrontRecordTypesApiDict,
)


class FieldDtoWorkfrontRecordTypesApi(SdkBaseModel):
    id: Optional[str] = UNSET
    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    customer_id: Optional[str] = Field(default=UNSET, alias="customerId")
    ims_org_id: Optional[str] = Field(default=UNSET, alias="imsOrgId")
    alias: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    type_: Optional[str] = Field(default=UNSET, alias="type")
    linked_field: Optional[FieldDtoWorkfrontRecordTypesApi] = Field(default=UNSET, alias="linkedField")
    description: Optional[str] = UNSET
    options: Optional[list[FieldOptionDtoWorkfrontRecordTypesApi]] = UNSET
    date_options: Optional[FieldDateOptionsDtoWorkfrontRecordTypesApi] = Field(default=UNSET, alias="dateOptions")
    number_options: Optional[FieldNumberOptionsDtoWorkfrontRecordTypesApi] = Field(default=UNSET, alias="numberOptions")
    reference_options: Optional[FieldReferenceOptionsDtoWorkfrontRecordTypesApi] = Field(
        default=UNSET, alias="referenceOptions"
    )
    lookup_options: Optional[FieldLookupOptionsDtoWorkfrontRecordTypesApi] = Field(default=UNSET, alias="lookupOptions")
    formula_options: Optional[FieldFormulaOptionsDtoWorkfrontRecordTypesApi] = Field(
        default=UNSET, alias="formulaOptions"
    )
    user_options: Optional[FieldUserOptionsDtoWorkfrontRecordTypesApi] = Field(default=UNSET, alias="userOptions")
    has_error: Optional[bool] = Field(default=UNSET, alias="hasError")


class FieldDtoWorkfrontRecordTypesApiDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[str]
    created_at: NotRequired[str]
    updated_by: NotRequired[str]
    updated_at: NotRequired[str]
    customer_id: NotRequired[str]
    ims_org_id: NotRequired[str]
    alias: NotRequired[str]
    display_name: NotRequired[str]
    type_: NotRequired[str]
    linked_field: NotRequired[FieldDtoWorkfrontRecordTypesApiDict]
    description: NotRequired[str]
    options: NotRequired[list[FieldOptionDtoWorkfrontRecordTypesApiDict]]
    date_options: NotRequired[FieldDateOptionsDtoWorkfrontRecordTypesApiDict]
    number_options: NotRequired[FieldNumberOptionsDtoWorkfrontRecordTypesApiDict]
    reference_options: NotRequired[FieldReferenceOptionsDtoWorkfrontRecordTypesApiDict]
    lookup_options: NotRequired[FieldLookupOptionsDtoWorkfrontRecordTypesApiDict]
    formula_options: NotRequired[FieldFormulaOptionsDtoWorkfrontRecordTypesApiDict]
    user_options: NotRequired[FieldUserOptionsDtoWorkfrontRecordTypesApiDict]
    has_error: NotRequired[bool]
