from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection import ConnectionOrStr
from .enums.object import ObjectOrStr


class RecordTypeExternalOptionsDto2(SdkBaseModel):
    """External options for external record types"""

    connection: Optional[ConnectionOrStr] = UNSET
    """External connection type"""

    object_: Optional[ObjectOrStr] = Field(default=UNSET, alias="object")
    """External object type"""

    fields: Optional[dict[str, str]] = UNSET
    """Field mappings between external and internal fields"""


class RecordTypeExternalOptionsDto2Dict(TypedDict):
    connection: NotRequired[ConnectionOrStr]
    object_: NotRequired[ObjectOrStr]
    fields: NotRequired[dict[str, str]]
