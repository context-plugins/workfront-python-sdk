from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordGroupDto2(SdkBaseModel):
    """Group of records with common field values"""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """ID of the field used for grouping"""

    value: Optional[Any] = UNSET
    """Value of the grouping field"""

    record_ids: Optional[list[str]] = Field(default=UNSET, alias="recordIds")
    """List of record IDs in this group"""

    count: Optional[int] = UNSET
    """Count of records in this group"""


class RecordGroupDto2Dict(TypedDict):
    field_id: NotRequired[str]
    value: NotRequired[Any]
    record_ids: NotRequired[list[str]]
    count: NotRequired[int]
