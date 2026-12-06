from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.date_format_workfront_record_types_api import DateFormatWorkfrontRecordTypesApiOrStr
from .enums.time_format_field_date_options import TimeFormatFieldDateOptionsOrStr


class FieldDateOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    date_format: Optional[DateFormatWorkfrontRecordTypesApiOrStr] = Field(default=UNSET, alias="dateFormat")
    time_format: Optional[TimeFormatFieldDateOptionsOrStr] = Field(default=UNSET, alias="timeFormat")


class FieldDateOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    date_format: NotRequired[DateFormatWorkfrontRecordTypesApiOrStr]
    time_format: NotRequired[TimeFormatFieldDateOptionsOrStr]
