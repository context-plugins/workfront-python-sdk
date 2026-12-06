from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.date_format import DateFormatOrStr
from .enums.time_format import TimeFormatOrStr


class FieldDateOptionsDtoFieldSnapshotDto(SdkBaseModel):
    """Date-specific configuration options"""

    date_format: Optional[DateFormatOrStr] = Field(default=UNSET, alias="dateFormat")
    """Date format"""

    time_format: Optional[TimeFormatOrStr] = Field(default=UNSET, alias="timeFormat")
    """Time format"""


class FieldDateOptionsDtoFieldSnapshotDtoDict(TypedDict):
    date_format: NotRequired[DateFormatOrStr]
    time_format: NotRequired[TimeFormatOrStr]
