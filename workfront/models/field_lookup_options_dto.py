from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel

if TYPE_CHECKING:
    from .field_dto_field_lookup_options_dto import FieldDtoFieldLookupOptionsDto, FieldDtoFieldLookupOptionsDtoDict


class FieldLookupOptionsDto(SdkBaseModel):
    """Lookup field options"""

    reference_field_id: Optional[str] = Field(default=UNSET, alias="referenceFieldId")
    """Reference field ID"""

    rollup: Optional[str] = UNSET
    """Rollup function (e.g., SUM, AVG, COUNT)"""

    source_field: Optional[FieldDtoFieldLookupOptionsDto] = Field(default=UNSET, alias="sourceField")
    """Source field being looked up"""


class FieldLookupOptionsDtoDict(TypedDict):
    reference_field_id: NotRequired[str]
    rollup: NotRequired[str]
    source_field: NotRequired[FieldDtoFieldLookupOptionsDtoDict]
