from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldOptionDtoWorkfrontRecordTypesApi(SdkBaseModel):
    name: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    color: Optional[str] = UNSET


class FieldOptionDtoWorkfrontRecordTypesApiDict(TypedDict):
    name: NotRequired[str]
    display_name: NotRequired[str]
    color: NotRequired[str]
