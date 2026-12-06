from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldOptionDto(SdkBaseModel):
    """Field option for single-select and multi-select fields"""

    name: Optional[Any] = UNSET
    """Name identifier for the option"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name for the option"""

    color: Optional[str] = UNSET
    """Color code for the option"""

    group_id: Optional[str] = Field(default=UNSET, alias="groupId")
    """Group ID for grouped options"""


class FieldOptionDtoDict(TypedDict):
    name: NotRequired[Any]
    display_name: NotRequired[str]
    color: NotRequired[str]
    group_id: NotRequired[str]
