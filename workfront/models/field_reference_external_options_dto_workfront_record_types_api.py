from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    connection_name: Optional[str] = Field(default=UNSET, alias="connectionName")
    object_name: Optional[str] = Field(default=UNSET, alias="objectName")
    connection_options: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionOptions")


class FieldReferenceExternalOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    connection_name: NotRequired[str]
    object_name: NotRequired[str]
    connection_options: NotRequired[dict[str, str]]
