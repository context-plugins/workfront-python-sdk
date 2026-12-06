from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordGroupDto(SdkBaseModel):
    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    value: Optional[dict[str, Any]] = UNSET
    record_ids: Optional[list[str]] = Field(default=UNSET, alias="recordIds")


class RecordGroupDtoDict(TypedDict):
    field_id: NotRequired[str]
    value: NotRequired[dict[str, Any]]
    record_ids: NotRequired[list[str]]
