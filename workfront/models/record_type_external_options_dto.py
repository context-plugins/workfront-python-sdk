from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordTypeExternalOptionsDto(SdkBaseModel):
    connection_name: Optional[str] = Field(default=UNSET, alias="connectionName")
    object_name: Optional[str] = Field(default=UNSET, alias="objectName")
    fields: Optional[dict[str, str]] = UNSET


class RecordTypeExternalOptionsDtoDict(TypedDict):
    connection_name: NotRequired[str]
    object_name: NotRequired[str]
    fields: NotRequired[dict[str, str]]
