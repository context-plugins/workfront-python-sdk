from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordTypeSectionDto(SdkBaseModel):
    name: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    record_type_ids: Optional[list[str]] = Field(default=UNSET, alias="recordTypeIds")


class RecordTypeSectionDtoDict(TypedDict):
    name: NotRequired[str]
    display_name: NotRequired[str]
    record_type_ids: NotRequired[list[str]]
