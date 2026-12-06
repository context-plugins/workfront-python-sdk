from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldReferenceExternalOptionsDtoFieldReferenceOptionsDto(SdkBaseModel):
    """External options for external references"""

    connection_name: Optional[str] = Field(default=UNSET, alias="connectionName")
    """Connection name"""

    object_name: Optional[str] = Field(default=UNSET, alias="objectName")
    """Object name in the external system"""

    connection_options: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionOptions")
    """Connection-specific options"""


class FieldReferenceExternalOptionsDtoFieldReferenceOptionsDtoDict(TypedDict):
    connection_name: NotRequired[str]
    object_name: NotRequired[str]
    connection_options: NotRequired[dict[str, str]]
