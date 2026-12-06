from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldReferenceLookupFieldDto(SdkBaseModel):
    """Lookup field configuration for reference fields"""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """Field ID to auto-create as a lookup from the linked record type"""

    rollup: Optional[str] = UNSET
    """Optional aggregation function: sum, avg, min, max, or dist"""


class FieldReferenceLookupFieldDtoDict(TypedDict):
    field_id: NotRequired[str]
    rollup: NotRequired[str]
