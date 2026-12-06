from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_workfront_records_api import ConnectionWorkfrontRecordsApiOrStr
from .enums.object_workfront_records_api import ObjectWorkfrontRecordsApiOrStr


class RecordExternalOptions(SdkBaseModel):
    connection: Optional[ConnectionWorkfrontRecordsApiOrStr] = UNSET
    object_: Optional[ObjectWorkfrontRecordsApiOrStr] = Field(default=UNSET, alias="object")
    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    connection_options: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="connectionOptions")
    link: Optional[str] = UNSET


class RecordExternalOptionsDict(TypedDict):
    connection: NotRequired[ConnectionWorkfrontRecordsApiOrStr]
    object_: NotRequired[ObjectWorkfrontRecordsApiOrStr]
    external_id: NotRequired[str]
    connection_options: NotRequired[dict[str, dict[str, Any]]]
    link: NotRequired[str]
