from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldMetadataDto(SdkBaseModel):
    """Field metadata"""

    origin_type: Optional[str] = Field(default=UNSET, alias="originType")
    """Origin type of the field"""

    extended_rollup: Optional[str] = Field(default=UNSET, alias="extendedRollup")
    """Extended rollup information"""


class FieldMetadataDtoDict(TypedDict):
    origin_type: NotRequired[str]
    extended_rollup: NotRequired[str]
