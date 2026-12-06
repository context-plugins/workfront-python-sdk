from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldReferenceLookupFieldDtoWorkfrontRecordTypesApi(SdkBaseModel):
    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    rollup: Optional[str] = UNSET


class FieldReferenceLookupFieldDtoWorkfrontRecordTypesApiDict(TypedDict):
    field_id: NotRequired[str]
    rollup: NotRequired[str]
