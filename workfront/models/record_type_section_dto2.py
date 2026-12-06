from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordTypeSectionDto2(SdkBaseModel):
    """Section for organizing and grouping record types within a workspace. Sections are ordered by their position in
    the array."""

    display_name: str = Field(alias="displayName")
    """Display name of the record type section"""

    record_type_ids: Optional[list[str]] = Field(default=UNSET, alias="recordTypeIds")
    """List of record type IDs included in this section"""


class RecordTypeSectionDto2Dict(TypedDict):
    display_name: str
    record_type_ids: NotRequired[list[str]]
