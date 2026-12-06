from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.date_format_field_date_options import DateFormatFieldDateOptionsOrStr
from .enums.time_format_field_date_options import TimeFormatFieldDateOptionsOrStr


class FieldDateOptionsFieldFormulaOptionsDto(SdkBaseModel):
    """Date options for date-type formulas"""

    date_format: Optional[DateFormatFieldDateOptionsOrStr] = Field(default=UNSET, alias="dateFormat")
    time_format: Optional[TimeFormatFieldDateOptionsOrStr] = Field(default=UNSET, alias="timeFormat")
    use_same_timezone_for_all_collaborators: Optional[bool] = Field(
        default=UNSET, alias="useSameTimezoneForAllCollaborators"
    )
    timezone_id: Optional[str] = Field(default=UNSET, alias="timezoneId")


class FieldDateOptionsFieldFormulaOptionsDtoDict(TypedDict):
    date_format: NotRequired[DateFormatFieldDateOptionsOrStr]
    time_format: NotRequired[TimeFormatFieldDateOptionsOrStr]
    use_same_timezone_for_all_collaborators: NotRequired[bool]
    timezone_id: NotRequired[str]
